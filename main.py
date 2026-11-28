import argparse
import sys
from pathlib import Path
import hashlib

parser = argparse.ArgumentParser(description='Compute SHA-256 hashes for individual UTF-8 text lines, excluding line endings.')
parser.add_argument("file", nargs="?", help="Input file (default: standard input)")
args = parser.parse_args()
try:
    data = Path(args.file).read_text(encoding='utf-8-sig') if args.file else sys.stdin.read()
    for index, line in enumerate(data.splitlines(), start=1):
        digest = hashlib.sha256(line.encode('utf-8')).hexdigest()
        print(f'{index} {digest}')
except (ValueError, OSError, ArithmeticError) as error:
    parser.exit(2, f"{error}\n")
