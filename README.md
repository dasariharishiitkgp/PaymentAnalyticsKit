# PaymentAnalyticsKit

Experimental open-source Python toolkit for exploring payment authorization and retry performance using synthetic data. AI-assisted initial implementation; review before production use. No employer data or proprietary rules are included.

## Quick start

Python 3.10+. Create and activate a virtual environment, then run:

```bash
pip install -e ".[dev,dashboard]"
python -m payment_analytics.synthetic --count 1000 --seed 42
python -m pytest
streamlit run app.py
```

## Metrics

- Attempt approval: approved attempts / all attempts.
- First attempt approval: approved first attempts / intents.
- Eventual approval: intents with any approval / intents.
- Retry recovery: eventually approved retried intents / retried intents.
- Decline breakdown: declined attempt counts by reason.
- Retry breakdown: observed approval by attempt number, not a causal estimate or optimized policy.

Empty denominators return zero. Amounts are integer minor units in one synthetic currency. The simulator is illustrative and not calibrated to real networks. Never upload cardholder data. The generator creates the full reproducible CSV; data/sample.csv is a small illustrative fixture.

## Contributing

Open an issue with a reproducible example, propose a focused change, and add tests. Use synthetic data only. This is an initial prototype; no external adoption is claimed.
