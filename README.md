# Computer Networks · IPv4 route lookup

Why does a printer route with metric 99 beat the default route with metric 1? The destination matches both, but the printer entry specifies all 32 bits.

Run this offline example with Python 3.9+. It reads a CSV and sends no packets.

```sh
python3 lookup.py campus.csv 10.20.4.7 10.20.4.8 192.0.2.1
python3 -m unittest -v
```

| Destination | Selected prefix | Interface | Reason |
| --- | --- | --- | --- |
| 10.20.4.7 | 10.20.4.7/32 | printer | Exact host route |
| 10.20.4.8 | 10.20.4.0/24 | lab | Metric 30 beats 50 at the same prefix |
| 192.0.2.1 | 0.0.0.0/0 | uplink | Only the default matches |

The trace lists every matching entry in preference order. This model uses one routing table, compares metrics only after prefix length and breaks remaining ties using file order. Real routers can distribute traffic among equal-cost paths.

## Experiment

Delete the printer row from a copy of the CSV. The /24 lab route should take over for 10.20.4.7. Next remove the default. The third address should become unreachable.

The scan and sort cost O(n + k log k) for n rows and k matches. Keeping every candidate makes the decision visible. A prefix trie is a useful extension for larger tables.
