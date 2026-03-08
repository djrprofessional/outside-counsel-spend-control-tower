# Outside Counsel Spend Control Tower

A starter GitHub project that demonstrates **legal project management discipline applied to outside counsel spend reduction**.

This app helps a legal team or legal operations function answer practical questions:
- Which matters are over budget?
- Which firms are generating the largest budget variance?
- Where should phase budgets be tightened or re-scoped?
- Which invoices should be flagged for review before approval?

## Why this project matters
The project is designed as a portfolio-ready example of:
- matter budgeting
- phase-level legal project management
- outside counsel guideline enforcement
- spend forecasting and variance analysis
- simple executive reporting

## Features
- Matter-level budget vs. actual tracking
- Phase-level variance analysis
- Simple forecast-to-completion logic
- Invoice flagging for budget breaches and staffing rate issues
- Dashboard pages for portfolio, firms, and flagged invoices

## Tech Stack
- Python
- Flask
- Pandas
- Bootstrap

## Quick Start
```bash
pip install -r requirements.txt
python seed_demo_data.py
python app.py
```

Then open `http://127.0.0.1:5000`.

## Repository Structure
```
outside-counsel-spend-control-tower/
├── app.py
├── seed_demo_data.py
├── requirements.txt
├── data/
│   ├── matters.csv
│   └── invoices.csv
├── src/
│   ├── analytics.py
│   └── rules.py
└── templates/
    ├── base.html
    ├── index.html
    ├── firms.html
    └── invoices.html
```

## Sample use case
A legal department loads open matters and invoice lines, then uses the dashboard to:
1. identify budget overruns,
2. detect high-risk firms or phases,
3. review invoices that breach guidelines,
4. target interventions that reduce external legal spend.

## Portfolio framing for GitHub / LinkedIn
This project demonstrates how legal project management can improve financial governance by converting matter, phase, and invoice data into actionable budget controls and review workflows.
