"""Alts momentum strategy (v270)."""

from typing import Any, Dict
from src.strategies.base import BaseStrategy


class AltsMomentumStrategy(BaseStrategy):
    """Momentum ranking with liquidity filter and StochRSI/Williams/ADX/MFI + OBV."""

    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        adx = market_snapshot.get("adx", 18.0)
        mfi = market_snapshot.get("mfi", 55.0)
        stoch_rsi = market_snapshot.get("stoch_rsi", 0.5)
        williams_r = market_snapshot.get("williams_r", -50.0)
        liquidity = market_snapshot.get("liquidity_usd", 0)
        obv_trend = market_snapshot.get("obv_trend", 0)

        action = "hold"
        confidence = 0.4
        if adx > 18 and 45 < mfi < 75 and 0.3 < stoch_rsi < 0.8 and -70 < williams_r < -20 and liquidity > 500_000 and obv_trend >= 0:
            action = "buy"
            confidence = 0.6

        return {
            "action": action,
            "confidence": confidence,
            "size_hint": 0.01,
            "rationale": "Alts momentum with StochRSI/Williams/ADX/MFI, liquidity, and OBV filter (paper stub).",
            "metadata": {"adx": adx, "mfi": mfi, "stoch_rsi": stoch_rsi, "williams_r": williams_r, "obv_trend": obv_trend, "version": "v270"},
        }
