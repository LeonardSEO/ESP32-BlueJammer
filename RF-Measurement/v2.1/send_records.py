"""Feed numbered test records to an owned E34 on a USB serial adapter."""
import argparse
import csv
import struct
import time
from pathlib import Path

import serial

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("port")
parser.add_argument("run", type=int)
parser.add_argument("count", type=int)
parser.add_argument("log", type=Path)
parser.add_argument("--address", type=lambda s: int(s, 0), default=0xFFFF)
parser.add_argument("--channel", type=int, default=4, choices=range(6))
args = parser.parse_args()
if not (0 <= args.run <= 0xFFFFFFFF and 0 < args.count <= 0x100000000 and 0 <= args.address <= 0xFFFF):
    parser.error("run and sequence must fit 32 bits and address must fit 16 bits")

prefix = struct.pack(">HB", args.address, args.channel)
with args.log.open("x", newline="") as log, serial.Serial(args.port, 9600, write_timeout=1) as modem:
    writer = csv.writer(log)
    writer.writerow(("run", "sequence", "completed_write_ns"))
    for sequence in range(args.count):
        record = struct.pack("<IIII", 0x56455032, args.run, sequence, sequence ^ 0xA5A5A5A5)
        message = prefix + record
        if modem.write(message) != len(message):
            raise IOError("incomplete write to source modem")
        modem.flush()
        writer.writerow((args.run, sequence, time.monotonic_ns()))
        log.flush()
        time.sleep(0.1)
