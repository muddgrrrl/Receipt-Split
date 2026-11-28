import argparse
import sys
from pathlib import Path
import decimal

parser = argparse.ArgumentParser(description='Split a decimal bill into equal shares in cents, assigning leftover cents in input order. First line is the amount, followed by one participant name per line.')
parser.add_argument("file", nargs="?", help="Input file (default: standard input)")
args = parser.parse_args()
try:
    data = Path(args.file).read_text(encoding='utf-8-sig') if args.file else sys.stdin.read()
    lines = data.strip().splitlines()
    if len(lines) < 2 or any(not name.strip() for name in lines[1:]):
        raise ValueError('Enter an amount followed by participant names')
    amount = decimal.Decimal(lines[0])
    if not amount.is_finite() or amount < 0 or amount != amount.quantize(decimal.Decimal('0.01')):
        raise ValueError('Expected a nonnegative amount in whole cents')
    base, extra = divmod(int(amount * 100), len(lines) - 1)
    for index, name in enumerate(lines[1:]):
        dollars, cents = divmod(base + (index < extra), 100)
        print(f'{name}: {dollars}.{cents:02}')
except (ValueError, OSError, ArithmeticError) as error:
    parser.exit(2, f"{error}\n")
