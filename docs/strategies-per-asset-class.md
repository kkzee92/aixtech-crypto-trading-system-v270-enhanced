# Strategies per Asset Class (v270)

## Overview
Adaptive multi-factor confluence with regime-aware weights. All strategies incorporate prior indicators plus **OBV trend for volume confirmation**, **RSI Divergence for confluence**, **VWAP distance for positioning**, StochRSI, Williams %R, CCI, ADX, MFI, Supertrend, BBW, CMO. Paper-only educational framework.

### BTC
Conservative trend-following with high ADX threshold (>25 for strong trend), StochRSI confirmation (avoid extremes), Williams %R in neutral range, CCI positive, MFI confirmation (40-70), Supertrend alignment, Kumo thickness preference, **positive OBV trend, no bearish RSI divergence, controlled VWAP distance**.

### ETH
Trend + funding rate awareness + relative strength to BTC, ADX/StochRSI/CCI/MFI filters, volume (OBV) and divergence confirmation.

### Major Alts
Momentum ranking with liquidity filter, ADX for persistence, StochRSI/Williams for entry timing, MFI for flow confirmation, OBV volume support.

### DeFi
Narrative + on-chain proxies + stricter ADX/StochRSI/CCI/MFI/anomaly/OBV/divergence controls.

See source strategies for parameter details. Always apply RiskGate.
