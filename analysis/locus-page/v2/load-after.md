Medians of 1 runs of tools/pageload.mjs. Times in ms, sizes in kB (1,000 bytes, with headers). "All in" is when the last file had arrived.

## Desktop width, no limit on speed

| Page | Requests | kB | html | js, css | pictures | data | First paint | Largest paint | Shift | Main thread | All in | Again: requests | kB | First paint | Largest paint |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| /wiki/locus | 6 | 94.7 | 22.1 | 17 | 55 | 0.6 | 204 | 204 | 0.000 | 122 | 134 | 1 | 0.4 | 76 | 76 |

## Desktop width, slow link (1.6 Mbit/s, 150 ms)

| Page | Requests | kB | html | js, css | pictures | data | First paint | Largest paint | Shift | Main thread | All in | Again: requests | kB | First paint | Largest paint |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| /wiki/locus | 6 | 94.6 | 22 | 17 | 55 | 0.6 | 456 | 456 | 0.000 | 64 | 1,000 | 1 | 0.4 | 228 | 228 |

## Phone width, no limit on speed

| Page | Requests | kB | html | js, css | pictures | data | First paint | Largest paint | Shift | Main thread | All in | Again: requests | kB | First paint | Largest paint |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| /wiki/locus | 6 | 94.6 | 22 | 17 | 55 | 0.6 | 68 | 68 | 0.000 | 83 | 71 | 1 | 0.4 | 48 | 48 |

## Phone width, slow link (1.6 Mbit/s, 150 ms)

| Page | Requests | kB | html | js, css | pictures | data | First paint | Largest paint | Shift | Main thread | All in | Again: requests | kB | First paint | Largest paint |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| /wiki/locus | 6 | 94.6 | 22 | 17 | 55 | 0.6 | 432 | 432 | 0.000 | 81 | 1,001 | 1 | 0.4 | 244 | 244 |
