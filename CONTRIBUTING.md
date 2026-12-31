# Contributing

Thanks for your interest in Dhaka TechMatch.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt -r requirements-dev.txt
cp .env.example .env  # optional; only needed for the AI report
streamlit run app.py
```

## Before opening a pull request

```bash
ruff check .
pytest
```

- Keep scoring/roadmap logic in `scoring.py` / `roadmap.py` (pure,
  testable) and Streamlit code in `app.py`.
- Add or update tests in `tests/` for behaviour changes.
- Never commit secrets (`.env`, `.streamlit/secrets.toml`, tokens).
- Market/company/salary data in this project is simulated for planning;
  do not present it as live job data.
