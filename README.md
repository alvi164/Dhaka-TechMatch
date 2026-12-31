# 🎯 Dhaka TechMatch

**Dhaka TechMatch** is a Streamlit career-intelligence app for Bangladesh's tech ecosystem. It helps students, junior engineers, and working professionals compare their current resume against role skill blueprints, identify missing skills, and build a practical 90-day hiring roadmap.

> **Honesty note — simulated data:** the company openings, salary bands, and market snapshots in this app are **illustrative simulations for planning**, generated from built-in blueprint data. They are **not live job postings** and do not imply that the named companies are currently hiring for those roles. Always verify live openings on Bdjobs, LinkedIn, and company career pages before applying.

## ✨ What's included

- **Dashboard UI** with sidebar workspace and tabbed reporting.
- **Local fit engine** that benchmarks a pasted resume against role-specific skill blueprints (no network call).
- **Simulated Dhaka-market snapshot** for fintech, logistics, software houses, startups, and remote teams.
- **Skill-gap analytics** showing matched skills, missing skills, and a percentage market-fit score.
- **90-day action roadmap** with monthly execution plans and portfolio project suggestions.
- **Optional AI recruiter report** through the Hugging Face OpenAI-compatible router when `HF_TOKEN` is available.
- **Export tools** for JSON career reports and Markdown roadmaps.

## 🔒 Privacy

- The local fit score is calculated in the app session and is not sent anywhere.
- If you enable the AI recruiter report, the resume text you paste **is sent to the Hugging Face router** (an external AI service). The app shows this notice and asks for explicit consent before sending.
- Remove phone numbers, email addresses, national ID numbers, and other sensitive personal details before pasting your resume. Resume input is limited to 20,000 characters.

## 🧠 Supported role blueprints

- Backend Engineer
- Frontend Engineer
- Full-Stack Engineer
- DevOps / Cloud Engineer
- Data / ML Engineer
- Product / QA Engineer

## 🛠️ Tech stack

- **App framework:** Streamlit
- **AI gateway:** Hugging Face router through the OpenAI Python SDK
- **Secrets:** `python-dotenv` (`.env`) and Streamlit secrets
- **Language:** Python 3.10+
- **Theme:** Streamlit theme settings in `.streamlit/config.toml`

## 📁 Project structure

```text
app.py            Streamlit UI only
scoring.py        Role blueprints, fit scoring, simulated market snapshot (pure, tested)
roadmap.py        90-day roadmap builder (pure, tested)
ai_report.py      Optional Hugging Face AI report (prompt, client, call)
tests/            pytest tests for the pure modules (no network)
```

## 🚀 Quick start

```bash
git clone https://github.com/alvi164/Dhaka-TechMatch.git
cd Dhaka-TechMatch
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

The app works fully without AI, using the built-in local fit engine.

## 🔐 Optional AI setup

For recruiter-style generated reports, add a Hugging Face token
(create one at https://huggingface.co/settings/tokens). Pick **one** method:

**Option A — `.env` file (local development):**

```bash
cp .env.example .env             # Windows: copy .env.example .env
# then edit .env and set:  HF_TOKEN=your_hugging_face_token
streamlit run app.py
```

**Option B — environment variable:**

```bash
export HF_TOKEN=your_hugging_face_token   # Windows PowerShell: $env:HF_TOKEN="your_hugging_face_token"
streamlit run app.py
```

**Option C — Streamlit secrets** (`.streamlit/secrets.toml`, git-ignored):

```toml
HF_TOKEN = "your_hugging_face_token"
```

Never commit a real token, `.env`, or `.streamlit/secrets.toml`.

## ☁️ Deploying on Streamlit Community Cloud

1. Push this repository to GitHub (public, or private with access granted).
2. Go to https://share.streamlit.io and sign in with GitHub.
3. Click **Create app**, choose this repository and branch, and set the main file path to `app.py`.
4. (Optional) In **Advanced settings → Secrets**, add `HF_TOKEN = "your_hugging_face_token"` to enable the AI report. Without it, the deployed app still works with the local fit engine.
5. Click **Deploy**. Streamlit Cloud installs `requirements.txt` automatically.

No live demo link is listed here because none has been verified; add one only after a deployment is confirmed working.

## 🧪 Tests and linting

```bash
pip install -r requirements-dev.txt
ruff check .
pytest
```

## 📦 Exports

After generating a report, use the **Export** tab to download:

- `dhaka-techmatch-report.json`
- `dhaka-techmatch-roadmap.md`

## ✅ Production-readiness notes

- Keep secrets out of Git and environment-specific config.
- Validate live job postings before applying; market snapshots are planning simulations.
- Add persistence/authentication only with a clear data-retention and privacy plan for resume text.
- Prefer clear portfolio evidence: deployed apps, GitHub READMEs, diagrams, tests, and measurable outcomes.

## 📄 License

MIT — see [LICENSE](LICENSE).

## 👤 Creator

Designed and developed by **Syad Mehedi Hasan Alvi**.
