#!/usr/bin/env python3
"""Apply suggested GitHub metadata only when explicitly invoked."""
import argparse,json,subprocess,re
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',required=True);p.add_argument('--dry-run',action='store_true');a=p.parse_args()
if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+',a.repo):p.error('Expected owner/repo')
m=json.loads((Path(__file__).resolve().parents[1]/'repository-metadata.json').read_text())
cmd=['gh','repo','edit',a.repo,'--description',m['description'],'--add-topic',','.join(m['topics'])]
print(json.dumps(cmd))
if not a.dry_run:subprocess.run(cmd,check=True)
# Set homepage only after verifying the Pages deployment.
