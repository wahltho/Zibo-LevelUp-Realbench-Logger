#!/usr/bin/env python3
"""Static public-profile review; writes only this review directory.

Does not run the analyzer/generator/tests, change package inputs, deploy,
build, publish, or operate X-Plane. Uses the bounded prior internal review
as selection evidence, not proof that omitted channels can never be useful.
"""
from __future__ import annotations

import ast
import collections
import csv
import hashlib
import json
import re
import subprocess
import zipfile
from pathlib import Path

PUBLIC = Path('/Users/wahltho/Documents/Projects/Zibo-LevelUp-Realbench-Logger')
MAIN = Path('/Users/wahltho/Documents/Projects/Zibo Mod')
OUT = Path(__file__).resolve().parent
PROFILE_REL = 'Resources/plugins/DataRefMonitor/profiles/zibomod-realbench.cfg'
PACKAGE = PUBLIC / 'ZiboRealbenchLogger'
PROFILE = PACKAGE / PROFILE_REL
INTERNAL = MAIN / 'Documentation/DataRefMonitor/profiles/zibomod-realbench.cfg'
DECISIONS = MAIN / 'Documentation/investigations/realbench_profile_review_2026_10_04/revised-channel-decisions.csv'
ANALYZER = MAIN / 'tools/real_737_benchmark.py'
REGISTRY = Path('/Users/wahltho/X-Plane 12/Resources/plugins/DataRefs.txt')
UPSTREAMS = (
    Path('/Users/wahltho/dev/Zibo Mod/Original/Zibo Mod Original/B737-800X'),
    Path('/Users/wahltho/dev/Zibo Mod/Original/737NG Series_V2.S1.50A'),
)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def channels(path: Path) -> list[dict]:
    result = []
    section = ''
    for number, line in enumerate(path.read_text().splitlines(), 1):
        if line.startswith('# '):
            section = line[2:]
        if not line.strip() or line.lstrip().startswith(('#', ';', '//')):
            continue
        fields = line.split('|')
        result.append(dict(line=number, section=section, dataref=fields[0],
                           type=fields[1], format=fields[2], label=fields[3],
                           start=int(fields[4]) if len(fields) > 4 else 0,
                           count=int(fields[5]) if len(fields) > 5 else 1,
                           row=line))
    return result


def upstream_inventory(root: Path) -> tuple[str, list[dict]]:
    chunks, files = [], []
    for path in sorted(root.rglob('*')):
        if not path.is_file() or not (path.suffix.lower() == '.lua' or path.name == 'zibomod.xpl'):
            continue
        data = path.read_bytes()
        files.append(dict(path=str(path.relative_to(root)), size=len(data), sha256=sha(data)))
        if path.suffix.lower() == '.lua':
            chunks.append(data.decode('utf-8', errors='ignore'))
        else:
            chunks.append(subprocess.run(['strings', '-a', str(path)], check=True,
                                         capture_output=True, text=True, errors='ignore').stdout)
    return '\n'.join(chunks), files


def token_present(dataref: str, inventory: str) -> bool:
    return bool(re.search(r'(?<![A-Za-z0-9_./-])' + re.escape(dataref)
                          + r'(?![A-Za-z0-9_./-])', inventory))


def main() -> None:
    public_rows, internal_rows = channels(PROFILE), channels(INTERNAL)
    with DECISIONS.open() as handle:
        decisions = {row['label']: row for row in csv.DictReader(handle)}
    all_labels = set(decisions)
    tree = ast.parse(ANALYZER.read_text())
    analyzer_lines = collections.defaultdict(list)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and node.value in all_labels:
            analyzer_lines[node.value].append(node.lineno)
    dynamic = {f'dest_runway_{x}' for x in ('start_lat', 'start_lon', 'end_lat', 'end_lon')}
    dependencies = set(analyzer_lines) | dynamic
    public_labels = {row['label'] for row in public_rows}
    retained = [row for row in public_rows if decisions[row['label']]['decision'] == 'KEEP']
    omitted = [row for row in public_rows if decisions[row['label']]['decision'] != 'KEEP']
    inventories, upstream_results = {}, []
    for root in UPSTREAMS:
        inventory, files = upstream_inventory(root)
        inventories[root.name] = inventory
        missing = [row['label'] for row in public_rows
                   if not row['dataref'].startswith(('sim/', 'DataRefMonitor/'))
                   and row['dataref'] not in inventory]
        substring_only = [row['label'] for row in public_rows
                          if not row['dataref'].startswith(('sim/', 'DataRefMonitor/'))
                          and row['dataref'] in inventory
                          and not token_present(row['dataref'], inventory)]
        upstream_results.append(dict(root=str(root), lua_files=sum(x['path'].endswith('.lua') for x in files),
                                     xpl_files=sum(x['path'].endswith('zibomod.xpl') for x in files),
                                     input_manifest_sha256=sha(json.dumps(files, sort_keys=True).encode()),
                                     missing=missing, substring_only=substring_only, files=files))
    compatible_additions = [row for row in internal_rows if row['label'] not in public_labels
                            and (row['dataref'].startswith(('sim/', 'DataRefMonitor/'))
                                 or all(token_present(row['dataref'], inventory)
                                        for inventory in inventories.values()))]
    conditional = [row for row in compatible_additions if row['dataref'].startswith('bp/')]
    additions = [row for row in compatible_additions if not row['dataref'].startswith('bp/')]
    proposed = retained + additions
    proposed_labels = {row['label'] for row in proposed}
    draft_lines = ['# REVIEW DRAFT ONLY - NOT THE DISTRIBUTED PROFILE.',
                   '# 385 channels: 361 retained public rows + 24 common/native context additions.',
                   '# Existing aliases, types, formats, array bounds and string limits are unchanged.',
                   '# Sampling and packaged preferences are unchanged; no private or BPB-owned additions.',
                   '']
    for line in PROFILE.read_text().splitlines():
        if not line.strip() or line.lstrip().startswith(('#', ';', '//')) or line.split('|')[3] in proposed_labels:
            draft_lines.append(line)
    draft_lines += ['', '# Additional upstream-compatible airdata, BARO/QNH and ground/control context']
    draft_lines += [row['row'] for row in additions]
    draft = '\n'.join(draft_lines).rstrip() + '\n'
    assert len(public_rows) == 515 and len(retained) == 361 and len(omitted) == 154
    assert len(additions) == 24 and len(proposed) == 385
    assert dependencies & public_labels <= proposed_labels
    assert len(proposed_labels) == len(proposed)
    assert all(not result['missing'] and not result['substring_only'] for result in upstream_results)
    registry = {line.split()[0]: line.split()[1] for line in REGISTRY.read_text().splitlines() if line.startswith('sim/')}
    native_without_registry = [row['label'] for row in public_rows if row['dataref'].startswith('sim/') and row['dataref'] not in registry]
    double_preferred = [dict(label=row['label'], dataref=row['dataref'], configured=row['type'], documented=registry[row['dataref']])
                        for row in public_rows if row['dataref'] in registry and registry[row['dataref']] == 'double' and row['type'] == 'float']
    manifest_checks = []
    for line in (PACKAGE / 'MANIFEST.txt').read_text().splitlines():
        match = re.match(r'^([a-f0-9]{64})  (.+)$', line)
        if match:
            manifest_checks.append(dict(path=match[2], matches=sha((PACKAGE / match[2]).read_bytes()) == match[1]))
    archives = []
    for name in ('737NGRealbenchLogger.zip', '737NGRealbenchLogger-0.1.4-toolkit.zip'):
        path = PUBLIC / 'dist' / name
        with zipfile.ZipFile(path) as archive:
            names = [entry.filename for entry in archive.infolist() if not entry.is_dir()]
            mismatches = [name for name in names if not (PACKAGE / name).is_file()
                          or archive.read(name) != (PACKAGE / name).read_bytes()]
        archives.append(dict(path=str(path.relative_to(PUBLIC)), sha256=sha(path.read_bytes()), files=names, payload_mismatches=mismatches))
    toolkit_manifest = json.loads((PUBLIC / 'dist/737NGRealbenchLogger-0.1.4-manifest.json').read_text())
    toolkit_checks = [dict(path=row['path'], hash_matches=sha((PACKAGE / row['path']).read_bytes()) == row['sha256'],
                           size_matches=(PACKAGE / row['path']).stat().st_size == row['size']) for row in toolkit_manifest['files']]
    release = json.loads(subprocess.run(['gh', 'release', 'view', '--json', 'tagName,publishedAt,url,assets'], cwd=PUBLIC,
                                       check=True, capture_output=True, text=True).stdout)
    remote_head = subprocess.run(['git', 'ls-remote', 'origin', 'HEAD', 'refs/heads/main'], cwd=PUBLIC,
                                 check=True, capture_output=True, text=True).stdout.splitlines()
    summary = dict(scope='Static source/package review and isolated review draft. No product edits/tests/build/deploy/release/runtime commands.',
                   public_head=subprocess.run(['git','rev-parse','HEAD'], cwd=PUBLIC, check=True,capture_output=True,text=True).stdout.strip(),
                   main_head=subprocess.run(['git','rev-parse','HEAD'], cwd=MAIN, check=True,capture_output=True,text=True).stdout.strip(),
                   hashes={str(p):sha(p.read_bytes()) for p in (PROFILE, INTERNAL, DECISIONS, ANALYZER, REGISTRY)},
                   public_channels=len(public_rows), internal_channels=len(internal_rows),
                   retained_channels=len(retained), removal_candidates=len(omitted), additions=len(additions),
                   proposed_channels=len(proposed), channel_reduction_percent=(1-len(proposed)/len(public_rows))*100,
                   analyzer_dependencies=len(dependencies), available_analyzer_dependencies=len(dependencies&public_labels),
                   retained_analyzer_dependencies=len(dependencies&proposed_labels), missing_dependencies=sorted(dependencies-public_labels),
                   protected_recent_use_or_capture=sum(row['label'] in public_labels and row['initial_decision']=='OPTIONAL'
                                                       and row['decision']=='KEEP' for row in decisions.values()),
                   omitted_groups=dict(collections.Counter(decisions[row['label']]['group'] for row in omitted)),
                   addition_rows=additions, conditional_provider_rows=conditional, draft_sha256=sha(draft.encode()),
                   upstream_results=upstream_results, native_without_registry=native_without_registry,
                   double_preferred=double_preferred, manifest_checks=manifest_checks,
                   archives=archives, toolkit_checks=toolkit_checks, remote_head=remote_head, release=release)
    (OUT / 'inventory.json').write_text(json.dumps(summary, indent=2) + '\n')
    (OUT / 'candidate-upstream-385.cfg').write_text(draft)
    with (OUT / 'channel-decisions.csv').open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=['label','dataref','type','format','start','count','decision','group','analyzer_lines','reason'], lineterminator='\n')
        writer.writeheader()
        for row in public_rows + additions:
            if row in additions:
                decision, group, reason = 'ADD', 'common_context', 'Retained current internal context; native/common upstream name; no third-party provider requirement.'
            else:
                old = decisions[row['label']]
                decision, group, reason = old['decision'], old['group'], old['reason']
            writer.writerow({**{key:row[key] for key in ['label','dataref','type','format','start','count']},
                             'decision':decision,'group':group,'analyzer_lines':','.join(map(str,analyzer_lines[row['label']])), 'reason':reason})
    print(json.dumps({key:summary[key] for key in ('public_channels','retained_channels','removal_candidates','additions','proposed_channels','available_analyzer_dependencies','retained_analyzer_dependencies','protected_recent_use_or_capture','draft_sha256')}, indent=2))


if __name__ == '__main__':
    main()
