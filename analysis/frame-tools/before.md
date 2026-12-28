Medians of 3 runs of tools/pageload.mjs. Times in ms, sizes in kB (1,000 bytes, with headers). "All in" is when the last file had arrived.

## Desktop width, no limit on speed

| Page | Requests | kB | html | js, css | pictures | data | First paint | Largest paint | Shift | Main thread | All in | Again: requests | kB | First paint | Largest paint |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| / | 4 | 1,164 | 44.7 | 0 | 65.7 | 1,054 | 332 | 332 | 0.000 | 264 | 248 | 1 | 0.4 | 236 | 240 |

## Desktop width, slow link (1.6 Mbit/s, 150 ms)

| Page | Requests | kB | html | js, css | pictures | data | First paint | Largest paint | Shift | Main thread | All in | Again: requests | kB | First paint | Largest paint |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| / | 5 | 182 | 44.7 | 0 | 65.7 | 72.1 | 264 | 508 | 0.045 | 238 | 1,303 | 2 | 37.2 | 440 | 440 |

## Phone width, no limit on speed

| Page | Requests | kB | html | js, css | pictures | data | First paint | Largest paint | Shift | Main thread | All in | Again: requests | kB | First paint | Largest paint |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| / | 4 | 1,164 | 44.7 | 0 | 65.7 | 337 | 240 | 240 | 0.000 | 189 | 204 | 1 | 0.4 | 148 | 148 |

## Phone width, slow link (1.6 Mbit/s, 150 ms)

| Page | Requests | kB | html | js, css | pictures | data | First paint | Largest paint | Shift | Main thread | All in | Again: requests | kB | First paint | Largest paint |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| / | 6 | 246 | 44.7 | 0 | 65.7 | 137 | 304 | 528 | 0.000 | 327 | 2,049 | 2 | 99.5 | 344 | 344 |
