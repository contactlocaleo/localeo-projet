"""Verify the local evidence of an epic lot without running tests or deployments."""

from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re

if __package__:
    from . import quality
else:
    import quality


def _object(value):
    return value if isinstance(value, dict) else {}


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def _sha(value, length):
    return isinstance(value, str) and bool(re.fullmatch(f"[0-9a-f]{{{length}}}", value))


def _instant(value):
    try:
        result = datetime.fromisoformat(value)
    except (TypeError, ValueError):
        return None
    return result if result.utcoffset() is not None else None


def _unique_keys(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Clé JSON dupliquée")
    return result


def _decode_json(content):
    return json.loads(content.decode("utf-8-sig"), object_pairs_hook=_unique_keys)


def _json_bytes(path):
    if not path.is_file() or path.stat().st_size > 8_000_000:
        raise ValueError("Fichier JSON absent ou trop volumineux")
    return path.read_bytes()


def _local_file(root, value):
    if not _text(value) or Path(value).is_absolute():
        raise ValueError("Chemin relatif attendu")
    path = (root / value).resolve()
    if not path.is_relative_to(root) or not path.is_file():
        raise ValueError("Fichier absent ou hors du répertoire autorisé")
    return path


def _verified_reference(root, reference, label, blockers, *, json_object=False):
    reference = _object(reference)
    try:
        path = _local_file(root, reference.get("path"))
        content = _json_bytes(path) if json_object else None
        fingerprint = hashlib.sha256(content).hexdigest() if json_object else quality.digest(path)
    except (OSError, ValueError, RuntimeError):
        blockers.append(f"{label}: fichier absent, illisible ou hors du répertoire autorisé")
        return None
    if reference.get("sha256") != fingerprint:
        blockers.append(f"{label}: empreinte invalide ou différente du fichier courant")
        return None
    if json_object:
        try:
            data = _decode_json(content)
            if isinstance(data, dict):
                return data
        except (ValueError, RecursionError):
            pass
        blockers.append(f"{label}: reçu JSON invalide")
        return None
    return path


def _accepted(decision, fingerprint, label, blockers):
    decision = _object(decision)
    at = _instant(decision.get("at"))
    if (decision.get("status") != "accepted" or not _sha(fingerprint, 64)
            or decision.get("sha256") != fingerprint or not _text(decision.get("by"))
            or at is None or at > datetime.now(timezone.utc)):
        blockers.append(f"{label}: décision acceptée, datée et liée à l'empreinte courante requise")


def _required(section, label, blockers):
    required = section.get("required")
    if type(required) is not bool:
        blockers.append(f"{label}: impact à qualifier (required)")
    elif not required and not _text(section.get("reason")):
        blockers.append(f"{label}: absence d'impact à justifier")
    return required is True


def _snapshot_candidates(root, registry, candidates, blockers):
    known = {repo["name"] for repo in registry["repositories"]}
    if not candidates or not candidates.keys() <= known:
        blockers.append("Candidats: dépôts de repositories.json et SHA complets requis")
    states = quality.snapshot(root, registry, repositories=candidates.keys() & known)
    for repo, state in states.items():
        if not _sha(candidates[repo], 40) or state["sha"] != candidates[repo]:
            blockers.append(f"Candidats: SHA déclaré différent de HEAD ou invalide pour {repo}")
        if state["status"] != "available" or state["dirty"] is not False:
            blockers.append(f"Candidats: dépôt absent, non vérifiable ou modifié pour {repo}")
    return states


def _check_quality_proof(root, registry, proof, states, label, blockers):
    check_id = proof.get("check")
    checks = registry["quality"]["checks"]
    if not _text(check_id) or check_id not in checks:
        blockers.append(f"{label}: contrôle inconnu dans repositories.json")
        return
    check = checks[check_id]
    dependencies = set(check.get("requires", ())) | {check["repository"]}
    if not dependencies <= states.keys():
        blockers.append(f"{label}: candidats manquants pour {', '.join(sorted(dependencies - states.keys()))}")
        return
    try:
        path = _local_file(root, proof.get("report"))
        report = _decode_json(_json_bytes(path))
        profile = _object(report).get("profile")
        if not _text(profile):
            raise ValueError("Profil absent")
        current = {name: states[name] for name in sorted(dependencies)}
        issues = quality.evidence_blockers(root, registry, report, current, profile=profile, check_id=check_id)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, RuntimeError):
        blockers.append(f"{label}: rapport qualité invalide, absent ou incompatible")
        return
    blockers.extend(f"{label}: {issue}" for issue in issues)
    if issues:
        return
    check_result = next(item for item in report["checks"] if item.get("id") == check_id)
    if type(report.get("schema_version")) is not int or type(check_result.get("exit_code")) is not int:
        blockers.append(f"{label}: version de rapport ou code de sortie invalide")
    start, finish = _instant(report.get("started_at")), _instant(report.get("finished_at"))
    check_start, check_finish = _instant(check_result.get("started_at")), _instant(check_result.get("finished_at"))
    if not all((start, finish, check_start, check_finish)) or not start <= check_start <= check_finish <= finish:
        blockers.append(f"{label}: dates du contrôle incohérentes")
    artifacts = check_result.get("artifacts", [])
    if not isinstance(artifacts, list):
        blockers.append(f"{label}: liste des artefacts invalide")
        return
    for artifact in artifacts:
        _verified_reference(path.parent, artifact, f"{label} (artefact)", blockers)


def _check_criteria(root, registry, criteria, candidates, states, phase, blockers):
    verified_checks = set()
    test_requirements = {}
    if not isinstance(criteria, list) or not criteria:
        blockers.append("Critères: liste non vide requise")
        return verified_checks, test_requirements
    for item in criteria:
        criterion = _object(item)
        identifier = criterion.get("id")
        if not _text(identifier) or identifier in test_requirements:
            blockers.append("Critères: identifiant absent ou dupliqué")
            continue
        test_required = criterion.get("test_required", False)
        test_requirements[identifier] = test_required is True
        label = f"Critère {identifier}"
        if type(test_required) is not bool:
            blockers.append(f"{label}: test_required doit être booléen")
        if phase == "implementation":
            continue
        if criterion.get("status") != "passed":
            blockers.append(f"{label}: résultat réussi requis")
        proofs = criterion.get("proofs")
        if not isinstance(proofs, list) or not proofs:
            blockers.append(f"{label}: preuve manquante")
            continue
        for item_proof in proofs:
            proof = _object(item_proof)
            before = len(blockers)
            if not _text(proof.get("case")):
                blockers.append(f"{label}: scénario vérifié à identifier dans la preuve")
            if "report" in proof or "check" in proof:
                _check_quality_proof(root, registry, proof, states, label, blockers)
                if criterion.get("status") == "passed" and len(blockers) == before:
                    verified_checks.add(proof["check"])
            else:
                _verified_reference(root, proof, label, blockers)
                if proof.get("candidates") != candidates:
                    blockers.append(f"{label}: preuve manuelle liée à des candidats différents ou inconnus")
    return verified_checks, test_requirements


def _check_required_checks(registry, required, verified_checks, phase, blockers):
    checks = registry["quality"]["checks"]
    if (not isinstance(required, list) or any(not _text(item) or item not in checks for item in required)
            or len(required) != len(set(required))):
        blockers.append("Contrôles requis: liste d'identifiants uniques de repositories.json attendue")
        return
    if phase != "implementation":
        for check in required:
            if check not in verified_checks:
                blockers.append(f"Contrôle requis sans preuve qualité valide: {check}")


def _check_migration(root, migration, candidates, phase, blockers):
    if not _required(migration, "Migration", blockers):
        return
    _verified_reference(root, migration.get("plan"), "Plan de migration", blockers)
    if phase == "implementation":
        return
    proof = _object(migration.get("proof"))
    repo = proof.get("repo")
    if proof.get("status") != "passed" or not _text(repo) or repo not in candidates or proof.get("sha") != candidates[repo]:
        blockers.append("Migration: preuve réussie liée à un SHA candidat requise")
    _verified_reference(root, proof, "Preuve de migration", blockers)


def _check_performance(root, performance, candidates, phase, blockers):
    if not _required(performance, "Performance", blockers) or phase == "implementation":
        return
    if performance.get("verdict") != "ACCEPTE" or performance.get("comparable") is not True:
        blockers.append("Performance: comparaison E59 acceptable et comparable requise")
    repo = performance.get("repo")
    baseline = _object(performance.get("baseline"))
    candidate = _object(performance.get("candidate"))
    if (not _text(repo) or repo not in candidates or candidate.get("sha") != candidates[repo]
            or not _sha(baseline.get("sha"), 40) or not _text(baseline.get("run_id"))
            or not _text(candidate.get("run_id")) or baseline.get("run_id") == candidate.get("run_id")):
        blockers.append("Performance: exécutions de référence et candidate distinctes, liées à leurs SHA, requises")
    summary = _verified_reference(root, performance.get("report"), "Rapport E59", blockers, json_object=True)
    if summary is not None and (summary.get("comparable") is not performance.get("comparable")
                                or any(summary.get(field) != performance.get(field)
                                       for field in ("verdict", "repo", "baseline", "candidate"))):
        blockers.append("Performance: la synthèse E59 ne correspond pas à la fiche")


def _check_test_scenarios(scenarios, requirements, *, services, blockers):
    if not isinstance(scenarios, dict):
        blockers.append("TEST: scénarios du reçu attendus sous forme d'objet indexé par critère")
        return
    passed = set()
    for identifier, item in scenarios.items():
        if identifier not in requirements:
            blockers.append(f"TEST: scénario associé à un critère inconnu ({identifier})")
            continue
        scenario = _object(item)
        status = scenario.get("status")
        if (status not in ("passed", "failed", "partial", "not_run")
                or not _text(scenario.get("case")) or not _text(scenario.get("reference"))):
            blockers.append(f"TEST: état, scénario et référence d'observation requis pour {identifier}")
            continue
        if status == "passed":
            passed.add(identifier)
    for identifier, required in requirements.items():
        if required and identifier not in passed:
            blockers.append(f"TEST: scénario réussi documenté requis pour le critère {identifier}")
    if services and not passed:
        blockers.append("TEST: au moins un scénario réussi documenté requis pour le lot applicatif")


def _check_test(root, test, candidates, migration, test_requirements, blockers):
    served = {repo: sha for repo, sha in candidates.items() if repo != "localeo-projet"}
    if test.get("environment") != "TEST" or test.get("served") != served:
        blockers.append("TEST: environnement ou versions effectivement servies différents du lot candidat")
    if "localeo-projet" in candidates and test.get("documentation_sha") != candidates["localeo-projet"]:
        blockers.append("TEST: révision documentaire observée différente du lot candidat")
    reference = _object(test.get("receipt"))
    receipt = _verified_reference(root, reference, "Reçu TEST", blockers, json_object=True)
    if receipt is not None:
        if any(receipt.get(field) != test.get(field) for field in ("environment", "served", "documentation_sha")):
            blockers.append("TEST: reçu incohérent avec l'environnement ou les versions de la fiche")
        _check_test_scenarios(receipt.get("scenarios"), test_requirements, services=bool(served), blockers=blockers)
        if migration.get("required") is True:
            repo = _object(migration.get("proof")).get("repo")
            record = _object(receipt.get("migration_registry"))
            if (not _text(repo) or repo not in candidates or record.get("status") != "verified"
                    or record.get("repo") != repo or record.get("sha") != candidates[repo]):
                blockers.append("TEST: registre de migration vérifié pour le SHA candidat requis")
    _accepted(test.get("decision"), reference.get("sha256"), "Acceptation TEST", blockers)


def check_epic(root, registry, lot, phase):
    blockers = []
    lot = _object(lot)
    if type(lot.get("schema_version")) is not int or lot["schema_version"] != 1:
        blockers.append("Version de fiche d'epic invalide ou non prise en charge")
    if not _text(lot.get("epic")) or not _text(lot.get("lot")):
        blockers.append("Identifiants d'epic et de lot requis")
    spec = _object(lot.get("specification"))
    _verified_reference(root, spec, "Spécification fonctionnelle", blockers)
    _accepted(spec.get("decision"), spec.get("sha256"), "Validation fonctionnelle", blockers)
    _verified_reference(root, lot.get("design"), "Conception", blockers)
    candidates = _object(lot.get("candidates"))
    states = _snapshot_candidates(root, registry, candidates, blockers) if phase != "implementation" else {}
    verified_checks, test_requirements = _check_criteria(
        root, registry, lot.get("criteria"), candidates, states, phase, blockers)
    quality_proofs = lot.get("quality_proofs", [])
    if not isinstance(quality_proofs, list):
        blockers.append("Contrôles du lot: liste quality_proofs invalide")
    elif phase != "implementation":
        for item_proof in quality_proofs:
            proof = _object(item_proof)
            before = len(blockers)
            _check_quality_proof(root, registry, proof, states, "Contrôle du lot", blockers)
            if len(blockers) == before:
                verified_checks.add(proof["check"])
    _check_required_checks(registry, lot.get("required_checks"), verified_checks, phase, blockers)
    migration = _object(lot.get("migration"))
    _check_migration(root, migration, candidates, phase, blockers)
    _check_performance(root, _object(lot.get("performance")), candidates, phase, blockers)
    if phase == "dossier":
        _check_test(root, _object(lot.get("test")), candidates, migration, test_requirements, blockers)
    if states and not blockers and quality.snapshot(root, registry, repositories=states) != states:
        blockers.append("Candidats: état des dépôts modifié pendant la vérification")
    return blockers


def check_epic_cli(root, path, phase):
    result = {"kind": "epic_check", "schema_version": 1, "epic": None, "lot": None, "phase": phase}
    try:
        root = root.resolve()
        lot = _decode_json(_json_bytes(root / path))
        registry = quality.load_registry(root)
        for key in ("epic", "lot"):
            value = _object(lot).get(key)
            if _text(value):
                result[key] = value
        blockers = check_epic(root, registry, lot, phase)
        code = 1 if blockers else 0
    except (OSError, ValueError, KeyError, TypeError, RuntimeError):
        blockers = ["Fiche JSON ou registre du workspace illisible ou invalide"]
        code = 2
    result.update(status="blocked" if blockers else "ready", blockers=blockers)
    print(json.dumps(result, ensure_ascii=False))
    return code
