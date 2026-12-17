# Findings

Last updated: December 17, 2026. All values come from Prof. Chang's aggregated files unless stated otherwise.

## 1. Tables 2, 3 and 4 of the paper are reproduced

- Table 2 (Ookla and bulk throughput, nine servers): all 36 values match.
- Tables 3 and 4 (six models at 50 ms, mean and CoV, nine servers, both directions): all 108 cells match the paper (`tables3_4_reproduction_vs_paper.csv`).
- Spacelink download drops the two failed runs (insufficient data, as the paper's footnote says). Spacelink upload uses all ten runs; that is the only way the published upload values reproduce.
- CoV is the sample standard deviation (ddof = 1) of the ten run means.
- Scope: this checks the table-building step from already-aggregated files. It does not check the raw-capture pipeline.

## 2. My own run vs. the group's results (Merit test `merit-multi-2026-02-06_0021`)

64 of 72 values (6 models × 6 bin sizes × 2 directions) match exactly. The 8 that differ all involve the DBSCAN outlier-filter models. The largest gap is upload at 10 ms (932.2 vs. 892.2 Mbps). Cause not yet known; a package-version difference is one hypothesis and is unchecked.

## 3. Bin-size comparison across nine servers

`bin_size_across_servers.csv` holds, for each bin size, selection and server, the filter deltas and the spread between the three models as a percent of bulk throughput. Median spread across servers (ALL selection):

| Bin (ms) | 1 | 2 | 5 | 10 | 50 | 100 |
|---|---|---|---|---|---|---|
| Download | 9.5% | 4.9% | 3.6% | 2.7% | 1.0% | 1.1% |
| Upload | 76.1% | 65.3% | 39.6% | 29.1% | 14.1% | 8.9% |

The spread is my own measure, not one reported in the paper. Download models agree early; upload models do not fully settle even at 100 ms.

## 4. Earlier single-test sweep

`merit_bin_size_summary.csv` and `merit_bin_size_sweep_notes.md` cover the first bin-size sweep on the Merit test alone. That run measures spread across all six models together, so its numbers are not comparable to section 3.

## Open questions

- Why the DBSCAN results differ between my run and the group's.
- How to define the best bin size (for example, a range covering about 90% of values).
- Whether the paper's shaded threshold, or a fixed one, should define unreliable cells.
