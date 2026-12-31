# Security Policy

## Reporting a vulnerability

Please report security issues privately to the repository owner through
GitHub (for example via a private security advisory on this repository,
if enabled) rather than opening a public issue with exploit details.
Include steps to reproduce and the affected version or commit.

## Secrets

- Never commit a real `HF_TOKEN`, `.env` file, or
  `.streamlit/secrets.toml`. Use `.env.example` as the template.
- If a token is ever committed or shared, revoke it immediately at
  https://huggingface.co/settings/tokens and create a new one.

## User data

- The local fit score is calculated in the app session.
- If the optional AI report is enabled, the pasted resume text is sent
  to the Hugging Face router. Users should remove sensitive personal
  details (phone, email, national ID) before pasting a resume.
