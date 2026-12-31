"""Optional AI recruiter report via the Hugging Face router.

Privacy note: when this feature is used, the resume text supplied by the
user is sent to the Hugging Face router (an external service) as part of
the prompt. The UI must surface that before any request is made.
"""

from openai import OpenAI

HF_ROUTER_URL = "https://router.huggingface.co/v1/"
DEFAULT_MODELS = [
    "meta-llama/Meta-Llama-3-8B-Instruct",
    "Qwen/Qwen2.5-7B-Instruct",
]
AI_TIMEOUT_SECONDS = 30.0


def get_client(hf_token, timeout=AI_TIMEOUT_SECONDS):
    """Return an OpenAI-compatible client, or None without a token."""
    if not hf_token:
        return None
    return OpenAI(base_url=HF_ROUTER_URL, api_key=hf_token, timeout=timeout)


def build_ai_prompt(target_role, experience_level, ecosystem, resume_text, fit_score, missing_skills):
    """Build the recruiter-report prompt (pure function)."""
    return f"""
You are a senior Bangladesh tech recruiter and career coach. Produce a concise, practical, industry-ready report.

Candidate target role: {target_role}
Experience level: {experience_level}
Target company ecosystem: {ecosystem}
Current profile/resume: {resume_text}
Local fit score from rule engine: {fit_score}%
Detected missing skills: {', '.join(missing_skills) if missing_skills else 'No major gaps detected'}

Use Markdown with these exact sections:
### Executive Hiring Verdict
### Dhaka Market-Matched Openings
### Skill Gap Assessment
### Portfolio Projects To Build
### 30-60-90 Day Roadmap
### Interview Preparation Checklist

Be realistic about Bangladesh hiring standards, salary expectations, portfolio evidence, and recruiter screening.
"""


def generate_ai_report(client, model, prompt):
    """Call the chat API and return the report text.

    Raises ValueError on an empty response; transport/API errors from the
    SDK (including timeouts) propagate to the caller for display.
    """
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.55,
    )
    if not response.choices:
        raise ValueError("The AI service returned no choices.")
    content = response.choices[0].message.content
    if not content or not content.strip():
        raise ValueError("The AI service returned an empty report.")
    return content.strip()
