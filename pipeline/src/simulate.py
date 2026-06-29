"""Phase 6 — ability-convergence simulation.

Simulated student with fixed true ability theta; repeatedly select nearest-rated
question, simulate outcome from theta vs. difficulty, update rating; log per step.
Plot rating vs. item number; show convergence for weak/average/strong learners.
"""
from __future__ import annotations
import random
from .elo import update, select_next, DEFAULT_RATING


def simulate_session(theta: float, question_bank, n_items: int = 30, seed: int = 42):
    """question_bank: list of (question_id, true_difficulty_rating)."""
    raise NotImplementedError("Phase 6: implement simulation loop.")
