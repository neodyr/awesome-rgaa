"""Résumer le rapport Lychee sans confondre filtrage HTTP et lien cassé."""
import json
import sys
from pathlib import Path

report = json.loads(Path(sys.argv[1]).read_text())
if not report['total']:
    sys.exit('Aucun lien analysé.')

print(f"## Liens vérifiés par Lychee ({report['unique']} URL distinctes)\n")
blocked = 0
for category in ('error_map', 'timeout_map', 'unsupported_map'):
    for source, links in report[category].items():
        for link in links:
            status = link['status']
            filtered = status.get('code') in (403, 429)
            blocked += int(filtered)
            level = 'warning' if filtered else 'error'
            label = 'Accès à vérifier manuellement' if filtered else 'Erreur'
            message = f"{label} — {link['url']} ({status['text']})"
            print(f"- {source} — {message}")
            print(f"::{level}::{message}", file=sys.stderr)

print(f"\n### Redirections ({report['redirects']})\n")
for source, links in report['redirect_map'].items():
    for link in links:
        print(f"- {source} — {link['origin']} → {link['redirects'][-1]['url']}")

if report['errors'] + report['timeouts'] + report['unsupported'] > blocked:
    sys.exit('Des liens sont à corriger. Consultez le résumé.')
