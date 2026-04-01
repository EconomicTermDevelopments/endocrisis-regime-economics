"""
endocrisis regime: computational implementation for macroeconomics analysis.

endocrisis regime refers to a persistent macroeconomic state where crisis conditions become self-reinforcing through endogenous mechanisms, such that the economy remains trapped in financial constraint equilibrium despite the absence of new exogenous shocks. Distinguished from temporary crisis episodes by the endogenous perpetuation of distressed conditions through feedback loops between leverage, credit constraints, and real economic activity. This module provides a reproducible calculator that validates the canonical channels, normalizes each series, computes a weighted index, and supports simple counterfactual policy simulation. The design is intentionally transparent so researchers can inspect how the concept moves from definition to code. Typical uses include comparative diagnostics, notebook-based scenario testing, and integration into empirical pipelines where consistent measurement matters as much as prediction.
"""
from __future__ import annotations

from typing import Optional

import numpy as np
import pandas as pd

# endocrisis regime channels track the observable anatomy of the canonical definition.
TERM_CHANNELS = [
    "financial_stress",  # Financial stress captures a distinct economic channel.
    "policy_space_constraint",  # Policy space constraint captures a distinct economic channel.
    "credit_fragility",  # Credit fragility captures a distinct economic channel.
    "expectation_instability",  # Expectation instability captures a distinct economic channel.
    "output_gap_persistence",  # Output gap persistence captures a distinct economic channel.
    "debt_rollover_risk",  # Debt rollover risk captures a distinct economic channel.
    "stabilization_capacity",  # Stabilization capacity mitigates exposure when it is high.
]

# Weighted channels preserve the repository's existing score logic.
WEIGHTED_CHANNELS = [
    "financial_stress",
    "policy_space_constraint",
    "credit_fragility",
    "expectation_instability",
    "output_gap_persistence",
    "debt_rollover_risk",
    "stabilization_capacity",
]

# Default weights encode the relative economic importance of each weighted channel.
DEFAULT_WEIGHTS: dict[str, float] = {
    "financial_stress": 0.2,  # Financial stress captures a distinct economic channel.
    "policy_space_constraint": 0.16,  # Policy space constraint captures a distinct economic channel.
    "credit_fragility": 0.16,  # Credit fragility captures a distinct economic channel.
    "expectation_instability": 0.14,  # Expectation instability captures a distinct economic channel.
    "output_gap_persistence": 0.12,  # Output gap persistence captures a distinct economic channel.
    "debt_rollover_risk": 0.12,  # Debt rollover risk captures a distinct economic channel.
    "stabilization_capacity": 0.1,  # Stabilization capacity mitigates exposure when it is high.
}


class EndocrisisRegimeCalculator:
    """
    Compute endocrisis regime index scores from tabular data.

    Parameters
    ----------
    weights : dict[str, float] | None
        Optional weights overriding DEFAULT_WEIGHTS. Keys must match
        WEIGHTED_CHANNELS and values must sum to 1.0.
    """

    def __init__(self, weights: Optional[dict[str, float]] = None) -> None:
        # Alternative weights are useful for robustness checks across specifications.
        self.weights = weights or DEFAULT_WEIGHTS.copy()

        # Exact key matching prevents silent omission of economically relevant channels.
        if set(self.weights) != set(WEIGHTED_CHANNELS):
            raise ValueError(f"Weights must include exactly these channels: {WEIGHTED_CHANNELS}")

        # Unit-sum weights keep the index interpretable across datasets.
        if abs(sum(self.weights.values()) - 1.0) >= 1e-6:
            raise ValueError("Weights must sum to 1.0")

    @staticmethod
    def _normalise(series: pd.Series) -> pd.Series:
        """
        Return min-max normalized values on the unit interval.
        """
        lo = float(series.min())
        hi = float(series.max())
        if hi == lo:
            # Degenerate channels should not create spurious variation.
            return pd.Series(np.zeros(len(series)), index=series.index)
        return (series - lo) / (hi - lo)

    def calculate_endocrisis_regime(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Compute normalized channels, composite scores, and qualitative bands.
        """
        # Full channel validation keeps the score tied to the canonical definition.
        missing = [channel for channel in TERM_CHANNELS if channel not in df.columns]
        if missing:
            raise ValueError(f"Missing endocrisis regime channels: {missing}")

        out = df.copy()
        for channel in TERM_CHANNELS:
            out[f"{channel}_norm"] = self._normalise(out[channel])

        # Positive channels intensify the mechanism while negative channels offset it.
        out["endocrisis_regime_index"] = (
            + self.weights["financial_stress"] * out["financial_stress_norm"]
            + self.weights["policy_space_constraint"] * out["policy_space_constraint_norm"]
            + self.weights["credit_fragility"] * out["credit_fragility_norm"]
            + self.weights["expectation_instability"] * out["expectation_instability_norm"]
            + self.weights["output_gap_persistence"] * out["output_gap_persistence_norm"]
            + self.weights["debt_rollover_risk"] * out["debt_rollover_risk_norm"]
            + self.weights["stabilization_capacity"] * (1.0 - out["stabilization_capacity_norm"])
        )

        # Three bands keep the metric usable in audits, papers, and dashboards.
        out["endocrisis_regime_band"] = pd.cut(
            out["endocrisis_regime_index"],
            bins=[-np.inf, 0.33, 0.66, np.inf],
            labels=["low", "moderate", "high"],
        )
        return out

    def simulate_policy(self, df: pd.DataFrame, channel: str, reduction: float = 0.2) -> pd.DataFrame:
        """
        Simulate a policy shock that reduces one observed channel.
        """
        if channel not in TERM_CHANNELS:
            raise ValueError(f"Unknown endocrisis regime channel: {channel}")
        if reduction < 0.0 or reduction > 1.0:
            raise ValueError("reduction must be between 0.0 and 1.0")

        # Counterfactual shocks translate reforms into score movements.
        df_policy = df.copy()
        df_policy[channel] = df_policy[channel] * (1 - reduction)
        return self.calculate_endocrisis_regime(df_policy)


if __name__ == "__main__":
    sample = pd.read_csv("endocrisis_regime_dataset.csv")
    calc = EndocrisisRegimeCalculator()
    print(calc.calculate_endocrisis_regime(sample)[["endocrisis_regime_index", "endocrisis_regime_band"]].head(10).to_string(index=False))

    scenario = calc.simulate_policy(sample, channel="financial_stress", reduction=0.15)
    print("\nPolicy Scenario Mean Index:")
    print(float(scenario["endocrisis_regime_index"].mean()))
