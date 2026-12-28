Medians of 3 runs of tools/pageload.mjs. Times in ms, sizes in kB (1,000 bytes, with headers). "All in" is when the last file had arrived.

## Desktop width, no limit on speed

| Page | Requests | kB | html | js, css | pictures | data | First paint | Largest paint | Shift | Main thread | All in | Again: requests | kB | First paint | Largest paint |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| / | 4 | 1,170 | 50.6 | 0 | 65.7 | 1,054 | 124 | 124 | 0.000 | 80 | 85 | 1 | 0.4 | 108 | 108 |

## Desktop width, slow link (1.6 Mbit/s, 150 ms)

| Page | Requests | kB | html | js, css | pictures | data | First paint | Largest paint | Shift | Main thread | All in | Again: requests | kB | First paint | Largest paint |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| / | 4 | 222 | 50.6 | 0 | 65.7 | 105 | 232 | 492 | 0.045 | 106 | 1,435 | 2 | 99.9 | 248 | 248 |

## Phone width, no limit on speed

| Page | Requests | kB | html | js, css | pictures | data | First paint | Largest paint | Shift | Main thread | All in | Again: requests | kB | First paint | Largest paint |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| / | 4 | 1,170 | 50.6 | 0 | 65.7 | 1,054 | 120 | 120 | 0.000 | 99 | 120 | 1 | 0.4 | 84 | 84 |

## Phone width, slow link (1.6 Mbit/s, 150 ms)

| Page | Requests | kB | html | js, css | pictures | data | First paint | Largest paint | Shift | Main thread | All in | Again: requests | kB | First paint | Largest paint |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| / | 4 | 221 | 50.6 | 0 | 65.7 | 105 | 204 | 204 | 0.000 | 83 | 1,436 | 2 | 99.9 | 212 | 212 |
