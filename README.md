# Generative AI for Scaling and Automating Network Data Analysis

CS 396 senior project, Calvin University (2026–27). Student: Osemudianmen Aisuodionoe-Shadrach. Advisor: Prof. Rocky Chang. Collaborator: Ben Kosters.

The project asks whether generative AI can reproduce and scale the FLETCH analysis of Ookla speed tests (throughput over short time bins, compared under six models) in a way researchers can trust.

This repository keeps the project's scripts, findings and AI-use records in one place. The project website is built from `docs/`.

| Folder | Contents |
|---|---|
| `scripts/` | `repro_tables.py`: rebuilds Tables 2–4 of the paper from the aggregated files and compares bin sizes across servers |
| `findings/` | Result tables and notes ([findings/README.md](findings/README.md)) |
| `ai-log/` | [AI_USE_LOG.md](ai-log/AI_USE_LOG.md): what an AI assistant produced, when, and how it was checked |
| `docs/` | Project website (GitHub Pages) |
| `data/` | Data policy only; no data is stored here ([data/README.md](data/README.md)) |

Related repositories: the working fork [Ose-97/speed-test-analysis](https://github.com/Ose-97/speed-test-analysis) and Ben Kosters's [upstream](https://github.com/benKosters/speed-test-analysis).

## Website

The site is plain HTML and CSS in `docs/`, with no build step. To publish it: **Settings → Pages → Deploy from a branch → `main` → `/docs`**. It will appear at `https://ose-97.github.io/genai-network-analysis/` if the repository keeps that name.

## Reproducing the table check

```
pip install numpy pandas
python3 scripts/repro_tables.py <folder with the *_aggregated_configuration_data.csv files> [output folder]
```

## Data policy

Raw captures (NetLog, TLS key logs) contain session keys and client IP addresses and are never committed. The research group's aggregated files are not committed until the group confirms they may be shared. `.gitignore` blocks both.

## License

Not yet chosen.
