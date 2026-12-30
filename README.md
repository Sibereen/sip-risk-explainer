# SIP Risk Explainer
AI in Finance hackathon project by Sibereen Sojan Vadakkan, Vistula University student.
Educational tool explaining why a single projected SIP value is misleading: Monte Carlo simulation (synthetic data) vs a fixed-return baseline, showing median, 10th/90th percentile and probability of ending below amount invested.
## Run
`python3 app.py --monthly 5000 --months 60 --risk medium`
No dependencies. Python 3.10+.
## Evaluation
Baseline = deterministic fixed monthly return (ignores volatility). Model = 1,000 seeded Monte Carlo paths. Comparing them shows the baseline hides downside risk: e.g. medium risk, 5,000 x 60 months, a material share of paths end below invested amount, which the baseline never shows. Reproducible via fixed seed 42.
## Limitations & risks
Synthetic normal returns; no fees, taxes, inflation, fund selection or market regimes. Not investment advice, no promised returns. Verify with a licensed adviser before decisions.
## Attribution
Python standard library only. No external datasets.
