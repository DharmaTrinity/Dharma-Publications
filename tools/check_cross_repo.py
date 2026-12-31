#!/usr/bin/env python3
"""Verify public discovery index targets and checksums against two explicit local trees."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import urllib.parse

ROOT=Path(__file__).resolve().parents[1]

def check(observatory):
    roots={'luraevim/Dharma-Publications':ROOT,'luraevim/Synthetic-Culture-Observatory':observatory.resolve()}
    data=json.loads((ROOT/'portal/public-index.json').read_text(encoding='utf-8'))
    checked=hashed=0
    def walk(v):
        nonlocal checked,hashed
        if isinstance(v,dict):
            if 'repository' in v and 'path' in v:
                repo=v['repository']; path=v['path']; q=PurePosixPath(path)
                if repo not in roots or q.is_absolute() or '..' in q.parts or '\\' in path or q.as_posix()!=path:
                    raise ValueError(f'Unsafe or non-public index target: {repo}/{path}')
                file=roots[repo]/path
                if file.is_symlink() or not file.resolve().is_relative_to(roots[repo]) or not file.is_file():
                    raise ValueError(f'Missing or unsafe index target: {repo}/{path}')
                for key,base in [('url',f'https://github.com/{repo}/blob/main/'),('raw_url',f'https://raw.githubusercontent.com/{repo}/main/')]:
                    if key in v and urllib.parse.unquote(v[key])!=base+path:
                        raise ValueError(f'Inconsistent {key}: {repo}/{path}')
                checked+=1
                if 'sha256' in v:
                    if hashlib.sha256(file.read_bytes()).hexdigest()!=v['sha256']:
                        raise ValueError(f'Index checksum mismatch: {repo}/{path}')
                    hashed+=1
            for child in v.values():walk(child)
        elif isinstance(v,list):
            for child in v:walk(child)
    walk(data)
    cases=data['observatory']['case_studies']
    catalogue=json.loads((roots['luraevim/Synthetic-Culture-Observatory']/cases['catalogue']['path']).read_text())
    assert cases['count']==catalogue['count'] and cases['studies']==catalogue['studies'], 'Case-study catalogue differs from public index'
    return checked,hashed

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--observatory-root',type=Path,required=True)
    args=parser.parse_args()
    count,digests=check(args.observatory_root)
    print(f'OK: {count} public index file entries and {digests} exact SHA-256 digests verified across both repositories')
