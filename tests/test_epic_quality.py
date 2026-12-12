"""Verify epic passages with real scoped quality reports and disposable Git repositories."""

from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts import epic_quality, quality


class EpicQualityTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        workspace = Path(temporary.name)
        self.root = workspace / 'project with spaces'
        self.backend = workspace / 'backend'
        for repository in (self.root, self.backend):
            repository.mkdir()
            self.git(repository, 'init', '-q')
        (self.root / '.gitignore').write_text('.artifacts/\n', encoding='utf-8')
        self.spec = self.write('function.md', '# Specification\n')
        self.design = self.write('design.md', '# Design\n')
        self.plan = self.write('migration.md', '# Plan\n')
        self.registry = {
            'repositories': [
                {'name': 'localeo-projet', 'path': '.'},
                {'name': 'localeo-backend', 'path': '../backend'},
                {'name': 'localeo-animation', 'path': '../absent'},
            ],
            'quality': {
                'release_profile': 'workspace',
                'profiles': {'backend': ['backend-test'], 'workspace': ['backend-test', 'animation-test']},
                'checks': {
                    'backend-test': {
                        'repository': 'localeo-backend',
                        'requires': ['localeo-projet', 'localeo-backend'],
                        'argv': ['python', '-c', 'import os;from pathlib import Path;'
                                 'Path(os.environ["LOCALEO_QUALITY_ARTIFACT_DIR"], "result.xml").touch()'],
                        'artifacts_required': True,
                    },
                    'animation-test': {'repository': 'localeo-animation', 'argv': ['python', '-c', 'pass']},
                },
            },
        }
        self.write('repositories.json', json.dumps(self.registry))
        (self.backend / 'model.py').write_text('pass\n', encoding='utf-8')
        self.candidates = {}
        for name, repo in (('localeo-projet', self.root), ('localeo-backend', self.backend)):
            self.git(repo, 'add', '--all')
            self.git(repo, 'commit', '-qm', 'Fixture')
            self.candidates[name] = self.git(repo, 'rev-parse', 'HEAD')
        self.report = self.root / '.artifacts' / 'quality.json'
        self.lot = {
            'schema_version': 1, 'epic': 'E99', 'lot': 'lot-1',
            'specification': {**self.spec, 'decision': self.accept(self.spec)},
            'design': self.design, 'candidates': self.candidates.copy(),
            'required_checks': ['backend-test'],
            'criteria': [{'id': 'CA-01', 'status': 'passed',
                          'proofs': [{'report': '.artifacts/quality.json', 'check': 'backend-test', 'case': 'Cas nominal'}]}],
            'migration': {'required': True, 'plan': self.plan,
                          'proof': {'status': 'passed', 'repo': 'localeo-backend', 'sha': self.candidates['localeo-backend'],
                                    **self.write('.artifacts/migration.txt', 'Migration réussie sur base jetable')}},
            'performance': {'required': False, 'reason': 'Aucun coût affecté.'},
        }

    @staticmethod
    def git(repo, *args):
        return subprocess.run(['git', '-C', str(repo), '-c', 'user.name=Test', '-c', 'user.email=test@example.invalid',
                               '-c', 'commit.gpgsign=false', '-c', 'core.hooksPath=nonexistent-hooks', *args],
                              capture_output=True, check=True, text=True).stdout.strip()

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding='utf-8')
        return {'path': name, 'sha256': quality.digest(path)}

    @staticmethod
    def accept(reference):
        return {'status': 'accepted', 'sha256': reference['sha256'], 'by': 'Opérateur fixture',
                'at': (datetime.now(timezone.utc) - timedelta(minutes=5)).isoformat()}

    def run_quality(self):
        report = quality.run_checks(self.root, self.registry, 'backend', execute=True,
                                    persist=quality.AtomicReportWriter(self.report))
        self.assertEqual(report['status'], 'passed')
        return report

    def record_performance(self, verdict='ACCEPTE', comparable=True):
        evidence = {'verdict': verdict, 'comparable': comparable, 'repo': 'localeo-backend',
                    'baseline': {'run_id': 'R0', 'sha': 'a' * 40},
                    'candidate': {'run_id': 'R1', 'sha': self.candidates['localeo-backend']}}
        self.lot['performance'] = {'required': True, **evidence,
                                   'report': self.write('.artifacts/e59.json', json.dumps(evidence))}

    def record_test(self, *, served_sha=None, with_registry=True, scenarios=None):
        candidates = self.lot['candidates']
        sha = candidates.get('localeo-backend')
        observation = {'environment': 'TEST', 'served': {'localeo-backend': served_sha or sha} if sha else {},
                       'documentation_sha': candidates['localeo-projet']}
        if scenarios is None:
            scenarios = {'CA-01': {'status': 'passed', 'case': 'Cas nominal sur TEST', 'reference': 'Compte rendu opérateur'}}
        receipt_data = {**observation, 'scenarios': scenarios}
        if with_registry:
            receipt_data['migration_registry'] = {'status': 'verified', 'repo': 'localeo-backend', 'sha': sha}
        receipt = self.write('.artifacts/test.json', json.dumps(receipt_data))
        self.lot['test'] = {**observation, 'receipt': receipt, 'decision': self.accept(receipt)}

    def blockers(self, phase):
        return epic_quality.check_epic(self.root, self.registry, self.lot, phase)

    def assert_blocked(self, phase, message):
        blockers = self.blockers(phase)
        self.assertTrue(any(message in reason for reason in blockers), blockers)

    def test_nominal_passages_accept_scoped_reports_with_unrelated_missing_repo(self):
        self.run_quality()
        self.record_performance()
        self.record_test()
        for phase in ('implementation', 'test', 'dossier'):
            with self.subTest(phase=phase):
                self.assertEqual(self.blockers(phase), [])

    def test_implementation_accepts_pending_criteria_and_no_candidate(self):
        self.lot['criteria'] = [{'id': 'CA-01', 'status': 'pending'}]
        del self.lot['candidates']
        self.assertEqual(self.blockers('implementation'), [])

    def test_specification_change_invalidates_approval_even_if_current_hash_is_declared(self):
        modified = self.write('function.md', '# Changement fonctionnel\n')
        self.lot['specification'].update(modified)
        self.assert_blocked('implementation', 'Validation fonctionnelle')

    def test_partial_criterion_blocks_despite_successful_command(self):
        self.run_quality()
        self.lot['criteria'][0]['status'] = 'partial'
        self.assert_blocked('test', 'Critère CA-01: résultat réussi requis')

    def test_required_dependency_omitted_from_candidate_blocks(self):
        self.run_quality()
        del self.lot['candidates']['localeo-projet']
        self.assert_blocked('test', 'candidats manquants pour localeo-projet')

    def test_required_check_needs_a_quality_proof_of_each_passed_control(self):
        self.run_quality()
        self.lot['required_checks'].append('animation-test')
        self.assert_blocked('test', 'Contrôle requis sans preuve qualité valide: animation-test')

    def test_quality_proof_of_lot_does_not_replace_criterion_proof(self):
        self.run_quality()
        self.lot['quality_proofs'] = [{'report': '.artifacts/quality.json', 'check': 'backend-test'}]
        self.lot['criteria'][0]['proofs'] = []
        self.assertEqual(self.blockers('test'), ['Critère CA-01: preuve manquante'])
        self.lot['criteria'][0]['proofs'] = [
            {**self.write('.artifacts/case.txt', 'Recette CA-01'), 'case': 'Cas manuel',
             'candidates': self.candidates.copy()}
        ]
        self.assertEqual(self.blockers('test'), [])

    def test_bad_candidate_revision_or_dirty_dependency_blocks(self):
        self.run_quality()
        self.lot['candidates']['localeo-backend'] = 'a' * 40
        self.assert_blocked('test', 'SHA déclaré différent de HEAD')
        self.lot['candidates']['localeo-backend'] = self.candidates['localeo-backend']
        self.write('uncommitted.md', 'Worktree modifié')
        self.assert_blocked('test', 'dépôt absent, non vérifiable ou modifié pour localeo-projet')

    def test_report_for_another_revision_is_rejected(self):
        report = self.run_quality()
        report['repositories_after']['localeo-backend']['sha'] = 'a' * 40
        self.report.write_text(json.dumps(report), encoding='utf-8')
        self.assert_blocked('test', 'Repository revision changed: localeo-backend')

    def test_expired_or_unsuccessful_check_is_rejected(self):
        report = self.run_quality()
        old = (datetime.now(timezone.utc) - timedelta(days=2)).isoformat()
        report.update(started_at=old, finished_at=old)
        report['checks'][0].update(status='not_run', exit_code=None)
        self.report.write_text(json.dumps(report), encoding='utf-8')
        self.assert_blocked('test', 'Missing or unsuccessful check: backend-test')
        self.assert_blocked('test', 'Quality evidence expired')

    def test_selected_artifact_hash_must_match(self):
        report = self.run_quality()
        artifact = report['checks'][0]['artifacts'][0]
        (self.report.parent / artifact['path']).write_text('modifié', encoding='utf-8')
        self.assert_blocked('test', '(artefact): empreinte')

    def test_manual_proof_must_be_hashed_and_bound_to_candidate(self):
        proof = {**self.write('.artifacts/case.txt', 'Contrôle manuel'), 'case': 'Cas manuel',
                 'candidates': self.candidates.copy()}
        self.lot['criteria'][0]['proofs'] = [proof]
        self.lot['required_checks'] = []
        self.assertEqual(self.blockers('test'), [])
        proof['candidates']['localeo-backend'] = 'a' * 40
        self.assert_blocked('test', 'preuve manuelle liée à des candidats différents')

    def test_e59_non_comparable_or_modified_verdict_blocks(self):
        self.run_quality()
        self.record_performance(verdict='NON COMPARABLE', comparable=False)
        self.assert_blocked('test', 'comparaison E59 acceptable et comparable requise')
        self.lot['performance'].update(verdict='ACCEPTE', comparable=True)
        self.assert_blocked('test', 'synthèse E59 ne correspond pas à la fiche')

    def test_test_receipt_must_match_candidate_and_registry(self):
        self.run_quality()
        self.record_test(served_sha='a' * 40, with_registry=False)
        self.assert_blocked('dossier', 'versions effectivement servies différents')
        self.assert_blocked('dossier', 'registre de migration vérifié')
        self.lot['test']['served']['localeo-backend'] = self.candidates['localeo-backend']
        self.assert_blocked('dossier', 'reçu incohérent')

    def test_test_required_scenario_partial_or_absent_blocks_despite_local_proofs(self):
        self.run_quality()
        self.lot['criteria'][0]['test_required'] = True
        self.assertEqual(self.blockers('test'), [])
        for scenarios in ({}, {'CA-01': {'status': 'partial', 'case': 'Cas nominal', 'reference': 'Observations'}}):
            with self.subTest(scenarios=scenarios):
                self.record_test(scenarios=scenarios)
                self.assert_blocked('dossier', 'scénario réussi documenté requis pour le critère CA-01')

    def test_application_lot_needs_passed_scenario_even_without_required_criterion(self):
        self.run_quality()
        self.record_test(scenarios={'CA-XX': {'status': 'passed', 'case': 'Autre cas', 'reference': 'Observation'}})
        self.assert_blocked('dossier', 'critère inconnu (CA-XX)')
        self.assert_blocked('dossier', 'au moins un scénario réussi documenté requis pour le lot applicatif')

    def test_criterion_test_required_must_be_boolean(self):
        self.lot['criteria'][0]['test_required'] = 'true'
        self.assert_blocked('implementation', 'test_required doit être booléen')

    def test_documentation_only_lot_allows_empty_test_scenarios(self):
        candidates = {'localeo-projet': self.candidates['localeo-projet']}
        proof = {**self.write('.artifacts/lecture.txt', 'Relecture documentaire'), 'case': 'Lecture',
                 'candidates': candidates}
        self.lot.update(candidates=candidates, required_checks=[], migration={'required': False, 'reason': 'Documentation'},
                        criteria=[{'id': 'CA-01', 'status': 'passed', 'proofs': [proof]}])
        self.record_test(with_registry=False, scenarios={})
        self.assertEqual(self.blockers('dossier'), [])

    def test_cli_writes_no_report_and_returns_json_for_invalid_input(self):
        def invoke(path):
            script = Path(quality.__file__).resolve()
            return subprocess.run([sys.executable, '-X', 'utf8', str(script), 'check-epic', '--root', str(self.root),
                                   '--phase', 'implementation', '--lot', str(path)], cwd=self.root.parent,
                                  capture_output=True, text=True, encoding='utf-8', timeout=15)

        reference = self.write('.artifacts/lot.json', json.dumps(self.lot))
        path = self.root / reference['path']
        previous = sorted(self.root.rglob('*'))
        result = invoke(reference['path'])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)['status'], 'ready')
        self.assertEqual(previous, sorted(self.root.rglob('*')))
        path.write_text('{illisible', encoding='utf-8')
        result = invoke(str(path))
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertEqual(json.loads(result.stdout)['status'], 'blocked')


if __name__ == '__main__':
    unittest.main()
