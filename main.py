import os, sys
# Revision: BTC number and reason re-checked against the 280-character gate.
ENTRY = '$41,850 at 00:00 UTC on 8 December 2026: after a 27% weekly flush to $40,833 on quantum fears, 76% of retail still long above a $40,000 put wall invites one more liquidation leg into Fed week, but an RSI of 15 keeps it from breaking the low.'
def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
