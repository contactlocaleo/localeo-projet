"""Controle hors reseau du workspace et des destinations de la migration."""
from __future__ import annotations
import argparse
import csv
import json
import re
import subprocess
from pathlib import Path


def inspect(root, *, historical=False):
    failures=[]
    registry=json.loads((root/'repositories.json').read_text(encoding='utf-8'))
    roots=[]
    for repo in registry['repositories']:
        path=(root/repo['path']).resolve()
        if not path.is_dir():
            failures.append('Depot absent: '+repo['name'])
            continue
        result=subprocess.run(['git','-C',str(path),'rev-parse','--show-toplevel'],capture_output=True,text=True)
        if result.returncode or Path(result.stdout.strip()).resolve()!=path:
            failures.append('Racine Git incorrecte: '+repo['name'])
        roots.append(path)
    if len(set(roots))!=5:
        failures.append('Cinq racines distinctes attendues')
    if historical:
        failures.extend(inspect_migration(root))
    return failures


def inspect_migration(root):
    failures=[]
    migrations=root/'docs/comptes-rendus/migrations'
    manifest=json.loads((migrations/'2026-09-18/migration-2026-09-18.json').read_text(encoding='utf-8'))
    current_paths={}
    moves=migrations/'2026-12-12/chemins.csv'
    if moves.is_file():
        with moves.open(encoding='utf-8', newline='') as stream:
            current_paths={row['source']: row['destination'] for row in csv.DictReader(stream)}
    for entry in manifest['files']:
        repository=root.parent/entry['target_repo']
        relative=current_paths.get(entry['target'], entry['target']) if repository == root else entry['target']
        target=repository/relative
        if not target.is_file():
            failures.append('Destination absente: '+entry['target_repo']+'/'+relative)
        if entry['action'] not in {'snapshot-runtime','contrat-genere-conserve','renvoi-local'}:
            old=root.parent/entry['repo']/entry['path']
            if old!=target and old.is_file() and entry['path']!='docs/README.md':
                failures.append('Copie originale restante: '+entry['repo']+'/'+entry['path'])
    markdown=subprocess.check_output(
        ['git', '-C', str(root), 'ls-files', '-z', '--cached', '--others', '--exclude-standard', '--', '*.md']
    ).decode('utf-8').split('\0')
    for relative in sorted(set(markdown) - {''}):
        file=root/relative
        if not file.is_file() or 'tmp' in Path(relative).parts:
            continue
        content=file.read_text(encoding='utf-8')
        if re.search(r'\]\(@localeo-',content):
            failures.append('Marqueur de fusion non resolu: '+file.relative_to(root).as_posix())
    return failures


def links(root):
    """Use the same Git-visible corpus and Markdown parser as the guidance check."""
    try:
        from scripts.check_guidance import check_guidance
    except ModuleNotFoundError:
        from check_guidance import check_guidance
    return check_guidance(root, [root], all_markdown=True)['errors']



def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--historical-migration', action='store_true', help='Audit historique du 18 septembre ; les retraits ultérieurs peuvent être légitimes.')
    parser.add_argument('--links-report',type=Path,help='Rapport JSON des liens manquants (inclut la dette historique).')
    args=parser.parse_args()
    root=Path(__file__).resolve().parents[1]
    failures=inspect(root, historical=args.historical_migration)
    if args.links_report:
        report=links(root)
        args.links_report.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(f'{len(report)} references documentaires a examiner dans {args.links_report}')
    for failure in failures:
        print(failure)
    if failures:
        return 1
    print('5 depots Git distincts controles.' if not args.historical_migration else 'Racines et destinations historiques controlees.')
    return 0


if __name__=='__main__':
    raise SystemExit(main())
