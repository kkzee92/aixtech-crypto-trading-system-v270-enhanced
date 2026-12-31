"""DeFi narrative strategy (v270)."""

from typing import Any, Dict
from src.strategies.base import BaseStrategy


class DeFiNarrativeStrategy(BaseStrategy):
    """Technical + on-chain narrative with stricter controls and StochRSI/CCI/ADX/MFI + OBV/divergence."""

    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        adx = market_snapshot.get("adx", 15.0)
        mfi = market_snapshot.get("mfi", 50.0)
        stoch_rsi = market_snapshot.get("stoch_rsi", 0.5)
        cci = market_snapshot.get("cci", 0.0)
        anomaly = market_snapshot.get("anomaly_score", 0.1)
        obv_trend = market_snapshot.get("obv_trend", 0)
        rsi_div = market_snapshot.get("rsi_divergence", "none")

        action = "hold"
        confidence = 0.35
        if adx > 20 and 40 < mfi < 70 and 0.2 < stoch_rsi < 0.75 and cci > -30 and anomaly < 0.15 and obv_trend >= 0 and rsi_div != "bearish":
            action = "buy"
            confidence = 0.55

        return {
            "action": action,
            "confidence": confidence,
            "size_hint": 0.008,
            "rationale": "DeFi with StochRSI/CCI/ADX/MFI, anomaly, OBV, and divergence controls (paper stub).",
            "metadata": {"adx": adx, "mfi": mfi, "stoch_rsi": stoch_rsi, "cci": cci, "obv_trend": obv_trend, "version": "v270"},
        }
