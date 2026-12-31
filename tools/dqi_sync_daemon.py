#!/usr/bin/env python3
import json, os, shutil, subprocess, time
from datetime import datetime
from pathlib import Path
SYNC = Path('/Users/speedsci/Desktop/量子优化/dqi_github_sync')
SRC = Path('/Users/speedsci/Desktop/量子优化/vqcc_dqi_cleansheet')
STOP = SYNC / '.stop_dqi_sync'

def run(*args):
    return subprocess.run(list(args), cwd=SYNC, text=True, capture_output=True)

def sync_once():
    dst = SYNC / 'dqi_progress'
    (dst / 'receipts').mkdir(parents=True, exist_ok=True)
    (dst / 'logs').mkdir(parents=True, exist_ok=True)
    for src, target in [
        (SRC/'PROGRESS.md', dst/'PROGRESS.md'),
        (SRC/'SUPERVISOR_LOG.md', dst/'SUPERVISOR_LOG.md'),
    ]:
        if src.exists(): shutil.copy2(src,target)
    rdir = SRC/'phase12_work'/'p12_pass3_gauge'/'receipts'
    for name,target_name in [
        ('summary.json','p12_pass3_summary.json'),('paired.json','paired.json'),
        ('salt0.json','salt0.json'),('salt1.json','salt1.json'),
        ('smoke2048.json','smoke2048.json'),('build.json','build.json')]:
        p=rdir/name
        if p.exists(): shutil.copy2(p,dst/'receipts'/target_name)
    p12=SRC/'phase12_work'
    if p12.exists():
        for p in p12.iterdir():
            if p.is_file() and p.suffix in {'.log','.json'}:
                shutil.copy2(p,dst/'logs'/p.name)
    (dst/'last_sync.txt').write_text('sync_time='+datetime.now().astimezone().isoformat()+'\n')
    run('/usr/bin/git','add','dqi_progress','.gitignore','tools/dqi_sync_daemon.py')
    diff=run('/usr/bin/git','diff','--cached','--quiet')
    if diff.returncode==0: return
    commit=run('/usr/bin/git','commit','-m','chore(dqi): sync supervisor progress')
    if commit.returncode!=0:
        (SYNC/'dqi_sync_daemon_error.log').write_text(commit.stdout+commit.stderr)
        return
    push=run('/usr/bin/git','push','origin','HEAD:dqi-supervisor-20270101')
    if push.returncode!=0: (SYNC/'dqi_sync_daemon_error.log').write_text(push.stdout+push.stderr)

while not STOP.exists():
    try: sync_once()
    except Exception as e: (SYNC/'dqi_sync_daemon_error.log').write_text(repr(e))
    time.sleep(60)
