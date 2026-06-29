"""Phase 7 — Gemini difficulty-labelling experiment (the original contribution).

Take ~30 questions with known empirical difficulty; ask Gemini for a BLIND
easy/medium/hard label (no performance data); Spearman-correlate labels vs. reality.
Also report the answer-key verification discard rate from bank generation.
"""
from __future__ import annotations
from .config import GEMINI_API_KEY


def label_question_blind(question_text: str, options: list[str]) -> str:
    """Return 'easy' | 'medium' | 'hard' from Gemini, given no performance data."""
    raise NotImplementedError("Phase 7: implement Gemini call.")


def correlate_labels(labels, empirical_difficulty):
    raise NotImplementedError("Phase 7: implement Spearman correlation.")
