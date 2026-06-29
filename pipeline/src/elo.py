"""Phase 3 — Elo engine + adaptive selection.

Update rule (identical to server/src/services/eloService.js):
  expected = 1 / (1 + 10 ** ((q_rating - s_rating) / 400))
  s_rating += K * (correct - expected)
  q_rating += K * (expected - correct)
Start everyone at 1200. K is the step size (try 24-32).
"""
from __future__ import annotations

DEFAULT_RATING = 1200.0
K = 32.0


def expected_score(s_rating: float, q_rating: float) -> float:
    return 1.0 / (1.0 + 10 ** ((q_rating - s_rating) / 400.0))


def update(s_rating: float, q_rating: float, correct: int, k: float = K):
    exp = expected_score(s_rating, q_rating)
    s_new = s_rating + k * (correct - exp)
    q_new = q_rating + k * (exp - correct)
    return s_new, q_new


def select_next(student_rating: float, candidates, bias: float = 30.0):
    """Return the candidate question whose rating is nearest student_rating + bias.
    `candidates` is an iterable of (question_id, rating). Bias upward to target ~70% success.
    """
    target = student_rating + bias
    return min(candidates, key=lambda qr: abs(qr[1] - target))


def run_elo(df):
    """Process responses_clean in order, return student_ratings, question_ratings."""
    raise NotImplementedError("Phase 3: implement over responses_clean.")
