"""Phase 4 — 2PL IRT fit + Elo-vs-IRT comparison.

Fit a 2-parameter logistic model (girth or py-irt), extract per-question difficulty b
(and discrimination a), then Spearman-correlate b against Elo question ratings.
"""
from __future__ import annotations


def fit_2pl(df):
    """Return per-question (a, b). TODO: pivot to student x item response matrix first."""
    raise NotImplementedError("Phase 4: implement with girth/py-irt.")


def compare_elo_irt(elo_ratings, irt_difficulty):
    """Return Spearman rho + data for the scatter plot."""
    raise NotImplementedError("Phase 4: implement comparison.")
