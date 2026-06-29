# AdaptIQ — Personalized Learning Through Adaptive Testing in Higher Education

Adaptive testing platform whose adaptation is a real, validated engine (Elo) rather than
an LLM prompt trick. The project has **two tracks** that share a question bank and a
response store.

## Track A — Research pipeline (the graded core)
`pipeline/` (Python). Validates the adaptive engines (Elo / IRT / BKT) on the public
EdNet dataset, runs the Gemini difficulty-labelling experiment, and produces every
figure used in the report.

## Track B — Demo app (proves it runs live)
`server/` (Node + Express + MongoDB) and `client/` (React + Vite + Tailwind).
Serves an adaptive quiz from a pre-generated, verified question bank; Elo runs the
live loop; a dashboard shows results including the ability-convergence chart.

## Repo layout
```
pipeline/   Python research pipeline (Track A)
server/     Express API + Mongo models + Gemini service (Track B)
client/     React frontend (Track B)
```

## Data & licensing
Validation uses EdNet (Riiid), released under CC BY-NC 4.0. Research use only.
**You must cite Riiid.** EdNet is TOEIC/English data and is used to validate the
engines; computer-science questions appear only in the demo bank. Never blend them
in a single claim.

## Quick start
See `pipeline/README.md`, `server/.env.example`, and `client/.env.example`.
Each folder installs and runs independently.
