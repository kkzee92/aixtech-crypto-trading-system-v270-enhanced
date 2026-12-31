# aixtech-crypto-trading-system-v270-enhanced

**v270 Enhanced Paper-Only Cryptocurrency Trading Information System**

Multi-factor adaptive strategies tailored per asset class (BTC, ETH, Major Alts, Mid/Small Caps, Stables, DeFi), refined technical indicators with multi-horizon alignment, **regime-adaptive dynamic weights**, adaptive confluence scoring (prior proxies + **OBV trend, RSI Divergence, VWAP distance + StochRSI, Williams %R, CCI, ADX, MFI, Supertrend, BBW, CMO, Ichimoku Kumo, refined SMI, VW-MACD**), advanced anomaly detection, and strengthened zero-trust cyber/data security architecture incorporating AI-agent harness patterns, expanded context redaction, structured output validation, and immutable audit chaining from zeekiankok92 and prior versions.

> **Educational / Research / Paper-Trading Framework Only**  
> This is **not** a production trading bot. Never use real API keys with withdrawal or transfer permissions. Prefer fully isolated paper trading, testnets, or simulated environments. The authors accept no liability for any losses.

## Key Enhancements in v270

- **Adaptive multi-factor strategies**: Regime-aware dynamic weighted confluence scoring (trending vs ranging vs volatile adjustments using ATR percentile + ADX + StochRSI + Williams %R + CCI + Kumo thickness + BBW + MFI + **OBV + RSI Divergence + VWAP**), volatility-adjusted thresholds and size scaling, refined multi-horizon (all prior + **volume confirmation via OBV trend, RSI divergence detection, VWAP positioning**).
- **New indicators/proxies**: On-Balance Volume (OBV) trend for volume confirmation and divergence; RSI Divergence (bullish/bearish/none) for higher confluence signals; VWAP distance for mean-reversion or trend strength assessment.
- **Improved asset-class specialization**: Distinct adaptive parameters and weight profiles for BTC (conservative, high ADX/StochRSI/Williams confirmation + Supertrend/Kumo preference + MFI + positive OBV + no bearish divergence + controlled VWAP), ETH (funding + relative + ADX + StochRSI + CCI + OBV), Alts (liquidity-ranked + ADX + StochRSI + Williams + OBV), DeFi (higher controls + on-chain + ADX + CCI + StochRSI + OBV/divergence).
- **Advanced anomaly & regime detection**: Pre-filters with dynamic thresholds driven by ATR percentile, ADX, StochRSI extremes, Williams %R, CCI, Kumo thickness, BBW, **OBV trend, RSI divergence flags, VWAP deviations**; enhanced for trend, flow, and volume strength; regime-aware size scaling and weight adjustment.
- **Strengthened zero-trust & data security**: Expanded redacted agent contexts (additional patterns for Solana/base58 keys, more exchange API formats including Kraken/Coinbase, password patterns, refined private key stubs, session tokens, hex variants); no raw keys; deterministic risk gates with tighter StochRSI/Williams/CCI/ADX/MFI/Supertrend/BBW/CMO + **OBV/RSI-Div/VWAP** checks; HMAC-chained immutable audit logs with correlation IDs and expanded metadata; multi-layer kill switches; input validation; AI-agent harness isolation patterns from zeekiankok92 (anything-llm / paperclip / ARTEX inspired); structured signal validation; rate-limit and circuit-breaker stubs.
- **New utilities**: Enhanced context redactor (expanded patterns), stronger audit chaining, OBV/RSI-Div/VWAP integration stubs, improved signal schema validation.
- **Builds on**: v269, prior aixtech series, and patterns from https://github.com/zeekiankok92.

## Architecture Overview

```
Data Ingestion (WebSocket + REST fallback + anomaly pre-filter + multi-source + prior + OBV + RSI Div + VWAP + StochRSI + Williams %R + CCI + ADX + MFI + Supertrend + BBW + CMO)
        ↓
Multi-Agent Analysis Layer (specialists — fully redacted snapshots only)
        ↓
Multi-Factor Strategy Modules (per asset class + adaptive indicators + regime-adaptive weighted confluence)
        ↓
Deterministic Risk Gate (hard-coded rules + anomaly + volatility + StochRSI + Williams + CCI + ADX + MFI + Supertrend + BBW + CMO + prior filters + liquidity + OBV + RSI Div + VWAP + ...)
        ↓
Paper / Simulated Execution Engine
        ↓
Immutable Audit Log + State Store + Monitoring / Kill Switch
```

See `docs/` for detailed architecture, security, and strategy documentation.

## Asset-Class Strategies (Enhanced v270)

| Asset Class          | Primary Style                          | Key Indicators                              | Risk Profile |
|----------------------|----------------------------------------|---------------------------------------------|--------------|
| BTC                  | Adaptive multi-horizon trend + regime + OBV/RSI-Div/VWAP/StochRSI/Williams/ADX/MFI/Supertrend | All prior + OBV, RSI Divergence, VWAP, StochRSI, Williams %R, CCI, ADX, MFI, Supertrend, BBW, CMO, Kumo/SMI/VW-MACD | Lower        |
| ETH                  | Trend + funding + relative strength    | All prior + OBV, RSI Div, StochRSI, CCI, ADX, MFI, Supertrend, CMO, BBW | Medium       |
| Major Alts           | Momentum + relative strength ranking   | All prior + OBV, StochRSI, Williams %R, ADX, MFI, Supertrend, BBW, CMO | Medium       |
| Mid/Small Caps       | High-vol breakout with liquidity filter| All prior + OBV, StochRSI, CCI, ADX, MFI, Supertrend, BBW, ATR percentile| Higher       |
| Stablecoins          | Peg deviation + yield monitoring       | Price deviation, Funding                    | Lowest       |
| DeFi tokens          | Technical + on-chain / narrative       | TVL proxy + OBV + RSI Div + StochRSI + CCI + ADX + MFI + Supertrend + CMO + BBW | Higher       |

## Quick Start (Paper Mode)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp config/example.env .env
# Edit .env carefully — never commit secrets

python -m src.main --mode paper --strategy btc_trend
```

## Security Checklist (Zero-Trust Focus)

- [ ] API keys only in env / secrets manager; trade-only scope (no withdraw)
- [ ] Agents never receive raw credentials; use redaction utilities
- [ ] IP allowlisting + TLS 1.3 + certificate pinning where possible
- [ ] Pre-trade risk gates + anomaly thresholds active
- [ ] Kill switches tested at strategy, account, and platform levels
- [ ] Immutable audit logs with HMAC chaining or signed entries
- [ ] Regular key rotation and secret scanning in CI
- [ ] Dependency pinning + vulnerability scanning
- [ ] Agent isolation, redacted context, input validation, structured output (AI harness patterns from zeekiankok92)
- [ ] Encryption at rest for state; least-privilege access controls
- [ ] StochRSI/Williams/CCI/ADX/MFI/Supertrend/BBW/CMO/OBV/RSI-Div/VWAP/regime filters to avoid low-strength entries
- [ ] Rate-limit and circuit-breaker stubs on data feeds
- [ ] Order-flow, CVD, ADX, MFI, StochRSI, Williams, CCI, Supertrend, BBW, CMO, OBV, and divergence monitoring for anomalies

## Disclaimer

Cryptocurrency trading involves substantial risk of loss. This software is provided solely for educational and research purposes. No guarantees of profitability or safety are made.

## License

MIT License — see [LICENSE](LICENSE).
