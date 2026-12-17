# AI-use log

An AI assistant (Claude, via claude.ai) helped with the items below. For every item, the student is responsible for the result. "Checked" says what was compared against what.

Model versions were not recorded for entries before December 16, 2026. From now on, each entry should note the model and, for analysis code, the prompt that produced it.

| Date | What the AI produced | Where | How it was checked |
|---|---|---|---|
| Nov 2026 | Commands for running Ben Kosters's scripts on a Merit test capture | not saved as a file | Overall speeds compared with the paper's Merit averages (within about 1%). Run steps still to be confirmed with Ben. |
| Nov–Dec 2026 | Drafts and edits of the Milestone 2 and 3 reports | CS396-project-report.pdf | Read and edited by the student; numbers traced to the pipeline output and the paper. |
| Dec 2026 | Speaker notes and slides for the status presentation | status presentation | Reviewed by the student before presenting. |
| Dec 14, 2026 | `scripts/repro_tables.py`, which rebuilds Tables 2–4 from the aggregated files | `scripts/` | All 36 Table 2 values and 108 Table 3/4 cells compared with the published tables: all match. |
| Dec 14, 2026 | Comparison of the student's Merit run with the group's results (64 of 72 match) | `findings/` | Compared value by value; the 8 differences are listed in `findings/README.md`. |
| Dec 14, 2026 | Bin-size comparison across nine servers | `findings/bin_size_across_servers.csv` | Recomputed from the same files; reported as the student's own measure, not the paper's. |
| Dec 17, 2026 | Added the December 14 results to the report (new Results section, updated status lines) | `docs/files/CS396-project-report.pdf` | Numbers copied from `findings/` and recomputed from the aggregated files; student to review. |
| Dec 16, 2026 | This repository's structure and the project website | `docs/`, `README.md` | Student to review before publishing. Model: Claude Sonnet 5.5. |

## Practices

- The AI proposes; the student verifies against the paper or the manual pipeline.
- Raw captures are never given to an AI service. Aggregated files are shared with an AI only after Prof. Chang agrees and the service's training setting has been checked.
