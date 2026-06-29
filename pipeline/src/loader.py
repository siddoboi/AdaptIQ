"""Phase 2 — EdNet KT1 + Contents/questions.csv -> one clean response table.

Output columns: student_id, question_id, correct, time_spent_ms, skill, timestamp

Verified EdNet KT1 schema (per-student CSV named u{id}.csv):
    timestamp     int64   Unix ms when the question was shown
    solving_id    int     learning-session id (a bundle); starts at 1
    question_id   str      "q{integer}"
    user_answer   str      chosen option, a single char 'a'..'d' (may be blank)
    elapsed_time  int      ms spent on the question

Contents/questions.csv (the metadata file, separate download):
    question_id     str    "q{integer}"   (join key)
    bundle_id       str
    explanation_id  str
    correct_answer  str    'a'..'d'       (needed to compute correctness)
    part            int    TOEIC part
    tags            str    semicolon/';'-separated skill tag ids, e.g. "1;2;179"
    deployed_at     int

Notes:
- KT1 has NO correctness column. We join question_id -> correct_answer.
- ~0.06% of rows have blank user_answer (student skipped). We drop them.
- 'tags' can hold multiple skills; we keep the first as the primary skill for BKT.
"""
from __future__ import annotations

import os
import random
from pathlib import Path

import pandas as pd
from tqdm import tqdm

from .config import (
    RAW_DIR,
    PROCESSED_DIR,
    RESPONSES_CLEAN,
    SAMPLE_N_STUDENTS,
    RANDOM_SEED,
)

# Where the per-student KT1 csvs live, and the metadata file.
# Adjust these two paths if your unzip layout differs.
KT1_DIR = RAW_DIR / "KT1"
QUESTIONS_CSV = RAW_DIR / "contents" / "questions.csv"


def load_questions_metadata() -> pd.DataFrame:
    """Read questions.csv; return question_id -> correct_answer + primary skill."""
    if not QUESTIONS_CSV.exists():
        raise FileNotFoundError(
            f"questions.csv not found at {QUESTIONS_CSV}. "
            "Download the EdNet 'Contents' zip and unzip it into data/raw/contents/."
        )
    q = pd.read_csv(QUESTIONS_CSV)
    # primary skill = first tag in the ';'-separated tags string
    q["skill"] = (
        q["tags"].astype(str).str.split(";").str[0].str.strip()
    )
    return q[["question_id", "correct_answer", "skill"]]


def _list_student_files(kt1_dir: Path) -> list[Path]:
    if not kt1_dir.exists():
        raise FileNotFoundError(
            f"KT1 directory not found at {kt1_dir}. "
            "Download the EdNet-KT1 zip and unzip it into data/raw/KT1/."
        )
    return [kt1_dir / f for f in os.listdir(kt1_dir) if f.endswith(".csv")]


def load_kt1_sample(n_students: int = SAMPLE_N_STUDENTS) -> pd.DataFrame:
    """Read a random sample of KT1 per-student logs, tagging each with its user_id."""
    files = _list_student_files(KT1_DIR)
    random.seed(RANDOM_SEED)
    if n_students < len(files):
        files = random.sample(files, n_students)

    frames = []
    for fp in tqdm(files, desc="reading KT1"):
        # user_id is the filename without '.csv'
        uid = fp.stem  # e.g. "u557804"
        df = pd.read_csv(fp, encoding="ISO-8859-15")
        df["student_id"] = uid
        frames.append(df)
    return pd.concat(frames, ignore_index=True)


def build_clean_table() -> pd.DataFrame:
    """Join logs to metadata, compute correctness + time, return the clean table."""
    logs = load_kt1_sample()
    meta = load_questions_metadata()

    # drop skipped questions (blank user_answer)
    before = len(logs)
    logs = logs[logs["user_answer"].notna()]
    logs = logs[logs["user_answer"].astype(str).str.strip() != ""]
    dropped = before - len(logs)

    merged = logs.merge(meta, on="question_id", how="inner")

    merged["correct"] = (
        merged["user_answer"].astype(str).str.strip()
        == merged["correct_answer"].astype(str).str.strip()
    ).astype(int)

    out = merged.rename(columns={"elapsed_time": "time_spent_ms"})[
        ["student_id", "question_id", "correct", "time_spent_ms", "skill", "timestamp"]
    ]

    # summary
    print(f"Dropped {dropped:,} skipped responses (blank user_answer).")
    print(
        f"Clean table: {len(out):,} responses | "
        f"{out['student_id'].nunique():,} students | "
        f"{out['question_id'].nunique():,} questions | "
        f"{out['skill'].nunique():,} skills | "
        f"overall correct = {out['correct'].mean():.3f}"
    )
    return out


if __name__ == "__main__":
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    df = build_clean_table()
    df.to_parquet(RESPONSES_CLEAN, index=False)
    print(f"Wrote {len(df):,} rows to {RESPONSES_CLEAN}")