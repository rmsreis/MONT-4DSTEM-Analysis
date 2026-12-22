"""Check that the data downloaded from Zenodo are in place and intact.

Usage (from the repository root):

    python check_data.py           # check that files exist and have the expected size
    python check_data.py --sha256  # also verify SHA-256 checksums (reads ~2.5 GB)

Expected files and checksums are listed in data_manifest.txt.
"""
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def sha256(path, chunk=1 << 20):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(chunk), b''):
            h.update(block)
    return h.hexdigest()


def main():
    verify = '--sha256' in sys.argv[1:]
    missing, wrong = [], []
    entries = [line.split() for line in (ROOT / 'data_manifest.txt').read_text().splitlines()
               if line.strip() and not line.startswith('#')]
    for digest, size, rel in entries:
        path = ROOT / rel
        if not path.is_file():
            missing.append(rel)
        elif path.stat().st_size != int(size) or (verify and sha256(path) != digest):
            wrong.append(rel)
    for rel in missing:
        print('missing  ', rel)
    for rel in wrong:
        print('corrupted', rel)
    n_ok = len(entries) - len(missing) - len(wrong)
    print(f'{n_ok}/{len(entries)} files OK' + (' (sizes and SHA-256)' if verify else ' (sizes only)'))
    return 1 if missing or wrong else 0


if __name__ == '__main__':
    sys.exit(main())
