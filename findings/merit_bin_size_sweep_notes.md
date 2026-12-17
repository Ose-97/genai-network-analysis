# Bin-size sweep (Merit baseline test)

**Question.** The FLETCH analysis turns a speed test's NetLog into a throughput time series by summing bytes into fixed time bins (50 ms in the paper). How much do the results depend on the bin size? This was not investigated before.

**Status.** First pass on a single test (Merit server, download and upload). Not yet run on the nine-server dataset or the 14 unreliable cases.

## What was run

- Test: `merit-multi-2026-02-06_0021`, one Ookla test captured with Ben's tool.
- Command, on a fresh copy of the test folder so results are not overwritten:

```
cd automation-scripts
./process-netlog-data.sh <copy of test folder> --save --all-configs
```

- `--all-configs` runs bin sizes **1, 2, 5, 10, 50 and 100 ms**, each with all data vs max-flow data and with the artifact filter on vs off (24 configurations per direction).
- Setup notes: `requirements.txt` did not install for me, so I installed numpy, pandas, matplotlib, scipy, scikit-learn and kneed directly. The NetLog filter needed `ookla-capture-tool/netlog-filter/package.json` containing `{"type":"commonjs"}` (committed on this branch).

## Files

| File | Contents |
|---|---|
| `results/merit_download_configuration_metrics.csv` | Raw output of the run, download |
| `results/merit_upload_configuration_metrics.csv` | Raw output of the run, upload |
| `results/merit_bin_size_summary.csv` | Six model estimates per bin size and how far apart they are |

## How the six estimates were built

I mapped the paper's models to columns by name. Please check this mapping.

- NF (no filter): `strict_mean_throughput_mbps` with the artifact filter off
- CS (DBSCAN only): `strict_mean_throughput_mbps_dbscan_only`
- CS-1G (DBSCAN plus 1 Gbps filter): `strict_mean_throughput_mbps_dbscan_and_1gbps`
- Each of these for ALL data and for MAX flow data (six in total)
- "Spread" = (highest estimate − lowest estimate) / bulk throughput

## Findings so far (one test, so treat as preliminary)

- **Bulk throughput does not depend on bin size.** Download 851.95 Mbps, upload 948.08 Mbps at every size.
- **Download:** the six estimates are 8.8% apart at 1 ms, 4.6% at 2 ms, and within about 1% of each other (and of bulk) from 5 ms upward. At 1 ms the 1 Gbps filter flags about 21% of bins as artifacts; by 10 ms about 1.5% (ALL data).
- **Upload:** the estimates do not agree at any bin size tried. Spread falls from 85% of bulk at 1 ms to 21% at 100 ms (25% at 50 ms). The 1 Gbps filter flags 17 to 43% of bins in the ALL runs, and the unfiltered MAX mean is above the 1 Gbps link rate.
- Upload bins reach several times the link rate at small bin sizes. A possible reason is that upload byte events record data handed to the operating system, not data on the wire. This is a guess and has not been checked.
- DBSCAN on upload with ALL data at 5 ms gives 852 Mbps, about 11% below the neighbouring bin sizes. Worth a closer look.

## Not done yet

- Bin sizes between and beyond the built-in list (25, 75, and above 100 ms).
- The nine-server dataset and the 14 cases the paper marks as unreliable.
- A definition of "best" bin size (the trade-off between spiky small bins and bins so large they hide changes).
