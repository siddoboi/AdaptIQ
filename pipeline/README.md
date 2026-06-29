# Pipeline (Track A)

Research pipeline: validate the adaptive engines on EdNet and run the Gemini experiment.

## Setup
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # then fill in GEMINI_API_KEY
```

## Get the data
1. Download EdNet **KT1** + the **questions metadata** file (CC BY-NC 4.0, cite Riiid).
2. Unzip into `data/raw/`.

## Run order (matches the Implementation Plan)
```
src/loader.py        # Phase 2: EdNet -> data/processed/responses_clean.parquet
src/elo.py           # Phase 3: Elo ratings + selection
src/irt.py           # Phase 4: 2PL difficulty + Elo-vs-IRT comparison
src/bkt.py           # Phase 5: per-skill mastery
src/simulate.py      # Phase 6: ability-convergence simulation
src/gemini_label.py  # Phase 7: LLM difficulty-labelling experiment
notebooks/results.ipynb   # Phase 8: regenerate every figure
```
