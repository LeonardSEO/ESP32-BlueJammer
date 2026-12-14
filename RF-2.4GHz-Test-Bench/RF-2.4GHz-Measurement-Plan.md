# 2.4 GHz nRF24L01+ link measurement plan

**Separate test bench.** This bench is physically and in software independent of
the Vepando carrier (`PCB/`) and of the shipped firmware archive (`Firmware/`,
left untouched). It uses **two standalone nRF24L01+ test nodes** that exchange
known, numbered test packets so you can measure packet reception, packet loss,
and the effect of distance and antenna placement under repeatable conditions —
all between your own devices only.

> Scope: link-quality characterisation of your own hardware. Stay within your
> local 2.4 GHz ISM allowance, use only your own devices, and keep transmit
> power at the level your region permits.

---

## 1. Equipment (two independent nodes)

| Item | Node A (TX / initiator) | Node B (RX / responder) |
| --- | --- | --- |
| MCU board | Any ESP32 / Arduino dev board | Any ESP32 / Arduino dev board |
| Radio | nRF24L01+ module (PA/LNA or bare) | nRF24L01+ module (same type as A) |
| Decoupling | 10 µF across VCC/GND at the module | 10 µF across VCC/GND at the module |
| Power | USB power bank | USB power bank |
| Readout | USB serial to a laptop / phone | USB serial to a laptop / phone |

Keep both radios identical (same module type, same antenna) so a change in the
measured link is caused by the **condition you changed**, not by mismatched
hardware. Use a 10 µF (plus optional 100 nF) cap directly at each module's
VCC/GND — the single most common cause of flaky nRF24 links is supply sag.

Mark fixed physical reference points (tape on the floor, a tripod height, a
compass bearing) so each run is repeatable.

---

## 2. Known test packet (fixed, numbered)

Use a fixed 32-byte nRF24 payload so every packet is identical in size and the
only variable is the sequence number:

```
byte  0..3   : magic    = 0x56 0x50 0x32 0x34   ("VP24")
byte  4..7   : seq       (uint32, little-endian, 0,1,2,…,N-1)
byte  8..11  : run_id    (uint32, identifies this run)
byte 12..31  : padding   = 0xA5 repeated (fills to 32 bytes)
```

- **Channel / data rate / power / address** are fixed per run (see the run log).
- Node A transmits `N` packets with incrementing `seq` at a fixed interval
  (e.g. N = 1000 packets, 10 ms apart = 100 packets/s).
- Node B listens on the same channel/address, and for each received packet
  checks the magic, records `seq`, and counts: received, duplicates, and gaps
  (missing sequence numbers = lost packets).

Two independent loss measurements are available and should both be logged:

- **RX-side (ground truth):** `received / N` at Node B = packet reception ratio
  (PRR). Loss = `N − received`.
- **TX-side (optional):** if you enable nRF24 auto-ACK, Node A's "delivered"
  count (ACK received) gives a second, radio-level view. Differences between the
  two hint at asymmetric links (A→B good, B→A weak).

A minimal protocol, described here as reference only (implement it on the two
standalone nodes, **not** in the `Firmware/` archive):

1. Node A sends `run_id`, `N`, interval, channel, rate, power in a short header
   packet, then streams the `N` numbered packets.
2. Node B counts received unique `seq` values for that `run_id`.
3. At the end, Node B prints: `run_id, N, received, duplicates, loss, PRR%`.
4. You copy those numbers, plus the one condition you changed, into the run log.

---

## 3. Fixed baseline (run this first, every session)

Establish a reference the other runs are compared against:

- Distance: **1.0 m**, line of sight, both antennas vertical, same height.
- Channel: one quiet channel (scan first; avoid Wi-Fi 1/6/11 overlap — e.g. try
  nRF channel 76 / 2476 MHz).
- Data rate: **250 kbps** (longest range) for the baseline.
- TX power: **LOW** (so you have headroom to see differences up and down).
- N = 1000 packets, 10 ms interval. Run **3 times**; the three PRRs should agree
  within a few percent, or your setup is not yet repeatable (fix that first).

---

## 4. One variable at a time

For each condition below, change **only that one variable** from the baseline,
run N = 1000 three times, and log the mean PRR. Return to baseline between
groups to confirm nothing drifted.

| Group | Variable swept | Suggested settings |
| --- | --- | --- |
| Distance | A↔B separation | 0.5, 1, 2, 5, 10, 20 m (line of sight) |
| Obstacle | one wall / body / metal between nodes | baseline distance, with/without |
| Antenna orientation | Node B antenna angle | 0°, 45°, 90° relative to A |
| Antenna placement | height / near-ground vs. raised | floor, table, 1.5 m tripod |
| Channel | nRF channel | e.g. 2, 26, 50, 76, 110 (watch Wi-Fi) |
| Data rate | 250 k / 1 M / 2 M | expect range ↓ as rate ↑ |
| TX power | MIN / LOW / HIGH / MAX | expect PRR ↑ with power |

Record every run in the log, even failed ones (PRR 0 % is data).

---

## 5. What to record per run (the log)

Use [`Run-Log-Template.csv`](Run-Log-Template.csv). One row per run:

`run_id, date, operator, condition_group, condition_value, distance_m,
channel, data_rate, tx_power, antenna_orientation, N_sent, N_received,
duplicates, loss, PRR_percent, notes`

- `N_sent` and `N_received` are the headline numbers the task asks for:
  how many packets were sent and how many were received.
- `loss = N_sent − N_received`; `PRR_percent = 100 × N_received / N_sent`.
- `condition_group` + `condition_value` capture **the one thing you changed**
  versus the baseline (e.g. `distance` / `5 m`, or `tx_power` / `MAX`).
- Put anything unusual (interference, people walking through, reflections) in
  `notes`.

Three repeats per condition → average the PRR and note the spread; a large
spread means the condition is marginal or the environment is noisy.

---

## 6. Reading the results

- **PRR vs distance** shows usable range at each data rate/power — the distance
  where PRR drops below your threshold (e.g. 99 %) is the practical limit.
- **Antenna orientation/placement** reveals nulls: large PRR swings from angle
  alone mean orientation matters for the enclosure design.
- **Data rate trade-off:** 250 kbps reaches furthest; 2 Mbps is shortest-range
  but lowest airtime. Pick the rate that holds your target PRR at your target
  distance.
- **TX-side vs RX-side loss:** if A→B (RX count) and the ACK-based count diverge,
  the link is asymmetric — note which direction is weaker.

Keep each session's filled-in log; the baseline rows let you compare sessions
and prove the measurements are repeatable.
