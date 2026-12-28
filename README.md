# Crypto Derivatives Math & Live Market Data Reference (`crypto-derivatives-math`)

Zero-dependency Python reference implementations for perpetual futures funding-rate normalization (1h/4h/8h → 8h & annualized), isolated-margin liquidation distance bands, and derivatives risk telemetry.

Live real-time dashboards and exchange feeds are published on **[BitcoinKevin](https://bitcoinkevin.com/)**.

## Live Derivatives Tools (Korean & English)

| Market Metric | Korean Live Tool | English Live Tool |
| --- | --- | --- |
| **Bitcoin Liquidation Map & Heatmap** | [비트코인 실시간 청산맵](https://bitcoinkevin.com/ko/tools/bitcoin-liquidation-map-live/) | [Live Bitcoin Liquidation Map](https://bitcoinkevin.com/en/tools/bitcoin-liquidation-map-live/) |
| **Bitcoin Funding Rate Comparison** | [비트코인 펀딩비 비교](https://bitcoinkevin.com/ko/tools/bitcoin-funding-rate/) | [Bitcoin Funding Rate](https://bitcoinkevin.com/en/tools/bitcoin-funding-rate/) |
| **Bitcoin Spot ETF Flows** | [비트코인 ETF 자금 흐름](https://bitcoinkevin.com/ko/tools/bitcoin-etf-flows/) | [Bitcoin ETF Flows](https://bitcoinkevin.com/en/tools/bitcoin-etf-flows/) |
| **Crypto Fear & Greed Index** | [암호화폐 공포·탐욕 지수](https://bitcoinkevin.com/ko/tools/crypto-fear-and-greed-index/) | [Crypto Fear & Greed Index](https://bitcoinkevin.com/en/tools/crypto-fear-and-greed-index/) |
| **Futures Screener** | [선물 스크리너](https://bitcoinkevin.com/ko/tools/futures-screener/) | [Futures Screener](https://bitcoinkevin.com/en/tools/futures-screener/) |
| **Crypto RSI Heatmap** | [암호화폐 RSI 히트맵](https://bitcoinkevin.com/ko/tools/crypto-rsi-heatmap/) | [Crypto RSI Heatmap](https://bitcoinkevin.com/en/tools/crypto-rsi-heatmap/) |
| **Open Interest Tracker** | [미결제약정 (Open Interest)](https://bitcoinkevin.com/ko/tools/crypto-open-interest/) | [Crypto Open Interest](https://bitcoinkevin.com/en/tools/crypto-open-interest/) |

## Quick Usage

```python
from derivatives_math import normalize_funding_rate, liquidation_cluster_levels

print(normalize_funding_rate(0.0001, 8.0))
# {'raw_pct': 0.01, 'interval_hours': 8.0, 'per_8h_pct': 0.01, 'annualized_pct': 10.95}

print(liquidation_cluster_levels(95000))
```

## Run Tests

```bash
python3 -m unittest discover -s tests -v
```

## Methodology & Guides
- [How to Read a Bitcoin Liquidation Heatmap (EN)](https://bitcoinkevin.com/en/learn/how-to-read-bitcoin-liquidation-heatmap/)
- [비트코인 청산 히트맵 읽는 법 (KO)](https://bitcoinkevin.com/ko/learn/how-to-read-bitcoin-liquidation-heatmap/)
- [Funding Rate & Open Interest Guide (EN)](https://bitcoinkevin.com/en/learn/funding-rate-and-open-interest/)

## License
MIT
