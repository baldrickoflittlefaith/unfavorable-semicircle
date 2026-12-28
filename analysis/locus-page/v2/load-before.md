Medians of 1 runs of tools/pageload.mjs. Times in ms, sizes in kB (1,000 bytes, with headers). "All in" is when the last file had arrived.

## Desktop width, no limit on speed

| Page | Requests | kB | html | js, css | pictures | data | First paint | Largest paint | Shift | Main thread | All in | Again: requests | kB | First paint | Largest paint |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| /wiki/locus | 7 | 332 | 21.8 | 28.1 | 5.7 | 276 | 160 | 160 | 0.000 | 183 | 188 | 1 | 0.4 | 60 | 60 |

## Desktop width, slow link (1.6 Mbit/s, 150 ms)

| Page | Requests | kB | html | js, css | pictures | data | First paint | Largest paint | Shift | Main thread | All in | Again: requests | kB | First paint | Largest paint |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| /wiki/locus | 7 | 332 | 21.7 | 28.1 | 5.7 | 276 | 440 | 440 | 0.000 | 79 | 2,042 | 1 | 0.4 | 220 | 220 |

## Phone width, no limit on speed

| Page | Requests | kB | html | js, css | pictures | data | First paint | Largest paint | Shift | Main thread | All in | Again: requests | kB | First paint | Largest paint |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| /wiki/locus | 5 | 45 | 21.7 | 17 | 5.7 | 0.6 | 60 | 60 | 0.000 | 50 | 51 | 1 | 0.4 | 44 | 44 |

## Phone width, slow link (1.6 Mbit/s, 150 ms)

| Page | Requests | kB | html | js, css | pictures | data | First paint | Largest paint | Shift | Main thread | All in | Again: requests | kB | First paint | Largest paint |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| /wiki/locus | 5 | 45 | 21.7 | 17 | 5.7 | 0.6 | 420 | 420 | 0.000 | 47 | 752 | 1 | 0.4 | 196 | 196 |
