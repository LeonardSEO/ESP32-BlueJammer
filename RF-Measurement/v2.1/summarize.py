"""Summarize one completed common-source run from the USB serial log."""
import argparse
import csv
import sys
from collections import Counter

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("log", type=argparse.FileType("r"))
parser.add_argument("run", type=int)
parser.add_argument("sent", type=int, help="actual consecutive source records starting at zero")
parser.add_argument("condition")
args = parser.parse_args()
if args.sent <= 0:
    parser.error("sent must be positive")

counts = {"A": Counter(), "B": Counter()}
for row in csv.reader(args.log):
    if not row:
        continue
    if row[0] in ("ERROR", "READY"):
        parser.error("capture must start after READY and contain no UART errors or restarts")
    if len(row) != 4 or row[0] not in counts:
        parser.error(f"unexpected log record: {row}")
    run, sequence, timestamp = map(int, row[1:])
    if run == args.run:
        if not 0 <= sequence < args.sent:
            parser.error(f"sequence {sequence} exceeds declared sender range")
        counts[row[0]][sequence] += 1

a, b = counts.values()
out = csv.writer(sys.stdout)
out.writerow(("run", "condition", "sent", "unique_a", "unique_b", "lost_a", "lost_b",
              "duplicates_a", "duplicates_b", "both", "only_a", "only_b", "neither"))
out.writerow((args.run, args.condition, args.sent, len(a), len(b), args.sent-len(a),
              args.sent-len(b), sum(a.values())-len(a), sum(b.values())-len(b),
              len(a.keys() & b.keys()), len(a.keys()-b.keys()), len(b.keys()-a.keys()),
              args.sent-len(a.keys() | b.keys())))
