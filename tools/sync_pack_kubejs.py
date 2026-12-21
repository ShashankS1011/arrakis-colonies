#!/usr/bin/env python3
"""Make pack/kubejs an exact copy of server/kubejs, as committed in the repository.

Usage:  python tools/sync_pack_kubejs.py            copy the files
        python tools/sync_pack_kubejs.py --check    only report differences (exit 1)

Only files known to git are copied, so local files never reach the pack. Run
"git add server/kubejs" first for new files, and "packwiz refresh" in pack/ after.
"""
import os
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SOURCE = 'server/kubejs/'
TARGET = 'pack/kubejs/'
SKIP = 'web_server.json'  # holds an auth token, never shared


def files(prefix):
    out = subprocess.run(['git', 'ls-files', '-z', prefix], cwd=ROOT, check=True,
                         capture_output=True, encoding='utf-8').stdout
    return {p[len(prefix):] for p in out.split('\0')
            if p and os.path.basename(p) != SKIP and os.path.isfile(os.path.join(ROOT, p))}


def read(prefix, name):
    with open(os.path.join(ROOT, prefix + name), 'rb') as f:
        return f.read()


def main():
    check = '--check' in sys.argv[1:]
    source, target = files(SOURCE), files(TARGET)
    # Line endings are ignored: git normalizes them, and Windows checkouts differ.
    changed = sorted(n for n in source
                     if not os.path.isfile(os.path.join(ROOT, TARGET + n))
                     or read(SOURCE, n).replace(b'\r\n', b'\n') != read(TARGET, n).replace(b'\r\n', b'\n'))
    extra = sorted(target - source)
    if check:
        for name in changed:
            print('differs or missing: ' + TARGET + name)
        for name in extra:
            print('not in server/kubejs: ' + TARGET + name)
        return 1 if changed or extra else 0
    for name in changed:
        path = os.path.join(ROOT, TARGET + name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        data = read(SOURCE, name)
        if b'\0' not in data:
            data = data.replace(b'\r\n', b'\n')  # packwiz hashes the bytes
        with open(path, 'wb') as f:
            f.write(data)
    for name in extra:
        os.remove(os.path.join(ROOT, TARGET + name))
    print('%d copied, %d removed' % (len(changed), len(extra)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
