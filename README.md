# Receipt-Split

Split a decimal bill into equal shares in cents, assigning leftover cents in input order. First line is the amount, followed by one participant name per line.

## Run locally

Requires Python 3.9 or later. Uses only the standard library.

```sh
python3 main.py example.txt
```

You can also pipe input to standard input. Example output:

```text
Ada: 3.34
Bo: 3.33
Cal: 3.33
```
