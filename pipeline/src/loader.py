"""Phase 2 — EdNet KT1 + metadata -> one clean response table.

Output columns: student_id, question_id, correct, time_spent_ms, skill, timestamp
Handles: question bundles, skill tags joined from the metadata file, student sampling.

NOTE: column names below are placeholders pending a schema check against the real
KT1 files. Verify EdNet KT1 + questions.csv columns before filling in the TODOs.
"""
from __future__ import annotations
import pandas as pd
from .config import RAW_DIR, PROCESSED_DIR, RESPONSES_CLEAN, SAMPLE_N_STUDENTS, RANDOM_SEED


def load_questions_metadata() -> pd.DataFrame:
    """Read EdNet questions metadata (holds skill tags). TODO: confirm filename/columns."""
    raise NotImplementedError("Phase 2: implement after schema check.")


def load_kt1_sample(n_students: int = SAMPLE_N_STUDENTS) -> pd.DataFrame:
    """Read a sample of KT1 per-student logs. TODO: confirm KT1 file layout."""
    raise NotImplementedError("Phase 2: implement after schema check.")


def build_clean_table() -> pd.DataFrame:
    """Join logs to skills, derive correctness + time, write parquet."""
    raise NotImplementedError("Phase 2: implement after schema check.")


if __name__ == "__main__":
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    df = build_clean_table()
    df.to_parquet(RESPONSES_CLEAN, index=False)
    print(f"Wrote {len(df):,} rows to {RESPONSES_CLEAN}")
