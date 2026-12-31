# Cyber & Data Security Architecture (v270)

## Zero-Trust Principles
- No implicit trust for any agent, feed, or component.
- All inputs validated and sanitized.
- Credentials never exposed to analysis layers; use ContextRedactor.
- Immutable HMAC-chained audit logs with correlation IDs and expanded metadata.

## AI-Agent Harness Isolation (inspired by zeekiankok92 patterns)
- Agents receive only fully redacted snapshots.
- Structured output validation before risk gate.
- Isolation boundaries between data ingestion, analysis, and execution.
- Expanded redaction for SSH private keys, Ethereum private key stubs, Solana/base58 keys, additional exchange API formats (Binance/Bybit/OKX/Kraken/Coinbase style), refined JWT/Azure/K8s patterns, AWS secret variants, session tokens, Telegram bot tokens, Discord webhooks, hex private key variants, password patterns.

## Key Components
- **ContextRedactor**: Pattern-based redaction of secrets, keys, tokens, private keys with expanded coverage (v270 additions for Solana, more exchanges, passwords).
- **AuditLogger**: HMAC chaining for tamper-evident logs with expanded metadata, version tracking, and correlation IDs (v270).
- **RiskGate**: Deterministic hard rules including StochRSI extremes, Williams %R extremes, CCI extremes, ADX extremes, MFI extremes, Supertrend direction, BB Width extremes, CMO extremes, Kumo thickness, SMI, VW-MACD, ATR percentile, anomaly score, liquidity, **OBV trend, VWAP distance, RSI divergence flags**.
- Multi-layer kill switches (strategy, account, platform).
- Rate-limit and circuit-breaker stubs on external feeds.
- Volume and divergence anomaly pre-filters.

## Recommendations
- Use secrets manager (not .env in prod).
- Trade-only API scopes.
- Regular secret scanning in CI.
- Dependency pinning and vulnerability scans.
- Encryption at rest for any state.
- Least-privilege and agent isolation per zeekiankok92 harness patterns.
- Monitor volume divergences and VWAP deviations as additional anomaly signals.
