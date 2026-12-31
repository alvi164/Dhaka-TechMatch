"""Pure scoring and market-simulation logic for Dhaka TechMatch.

This module has no Streamlit or network dependencies so it can be unit
tested in isolation. The company, salary, and opening data below are
illustrative planning simulations, not live job postings.
"""

ROLE_BLUEPRINTS = {
    "Backend Engineer": {
        "skills": [
            "python", "java", "node.js", "django", "fastapi", "spring boot",
            "postgresql", "redis", "docker", "rest api", "microservices",
        ],
        "projects": ["Payment ledger API", "Role-based admin dashboard", "Queue-backed notification service"],
        "companies": ["bKash", "Nagad", "ShopUp", "Brain Station 23"],
    },
    "Frontend Engineer": {
        "skills": ["javascript", "typescript", "react", "next.js", "redux", "tailwind", "html", "css", "api integration", "testing"],
        "projects": ["Fintech onboarding flow", "Marketplace product dashboard", "Analytics-heavy admin portal"],
        "companies": ["Pathao", "Chaldal", "10 Minute School", "Sheba Platform"],
    },
    "Full-Stack Engineer": {
        "skills": ["javascript", "typescript", "react", "node.js", "python", "postgresql", "docker", "rest api", "authentication", "cloud"],
        "projects": ["SaaS subscription app", "Courier tracking platform", "Multi-tenant CRM"],
        "companies": ["Selise", "TigerIT", "BJIT", "Kaz Software"],
    },
    "DevOps / Cloud Engineer": {
        "skills": ["linux", "docker", "kubernetes", "aws", "ci/cd", "terraform", "nginx", "monitoring", "bash", "security"],
        "projects": ["Blue-green deployment pipeline", "Kubernetes monitoring stack", "Secure cloud landing zone"],
        "companies": ["DataSoft", "SSL Wireless", "Brain Station 23", "Remote-first teams"],
    },
    "Data / ML Engineer": {
        "skills": [
            "python", "sql", "pandas", "scikit-learn", "machine learning",
            "etl", "airflow", "postgresql", "dashboard", "statistics",
        ],
        "projects": ["Customer churn model", "Job-market skill dashboard", "ETL pipeline for transaction analytics"],
        "companies": ["bKash", "ShopUp", "iFarmer", "Arogga"],
    },
    "Product / QA Engineer": {
        "skills": [
            "agile", "jira", "test cases", "api testing", "postman",
            "automation", "selenium", "analytics", "documentation", "communication",
        ],
        "projects": ["Regression suite for mobile wallet", "Product requirement document", "Bug triage dashboard"],
        "companies": ["Pathao", "Chaldal", "TigerIT", "Therap Services"],
    },
}

COMPANY_ECOSYSTEMS = [
    "Fintech Startups (bKash, Nagad, Upay)",
    "Ride-Sharing & Logistics (Pathao, Chaldal, Paperfly)",
    "Local Software Houses (TigerIT, Brain Station 23, Kaz Software)",
    "EdTech / HealthTech / Impact Startups",
    "Global Tech Hubs / Remote Teams",
]

LEARNING_RESOURCES = {
    "Backend": ["Build APIs with authentication", "Learn SQL indexing and transactions", "Practice Dockerized deployments"],
    "Frontend": ["Ship React/Next.js portfolio projects", "Add testing and accessibility checks", "Practice API state management"],
    "DevOps": ["Automate CI/CD", "Deploy to a cloud VM", "Add logs, metrics, and alerts"],
    "Data": ["Create reproducible notebooks", "Build ETL pipelines", "Publish dashboards with business insights"],
}

EXPERIENCE_LEVELS = [
    "Student / Fresh Graduate",
    "Junior Developer (1-2 years)",
    "Mid-Level Engineer (3+ years)",
    "Senior / Lead (5+ years)",
]

_SALARY_BANDS_BDT = {
    "Student / Fresh Graduate": (25000, 45000),
    "Junior Developer (1-2 years)": (45000, 80000),
    "Mid-Level Engineer (3+ years)": (80000, 150000),
    "Senior / Lead (5+ years)": (150000, 280000),
}


def normalize(text):
    """Lowercase text and canonicalise a couple of common spellings."""
    return (text or "").lower().replace("nodejs", "node.js").replace("nextjs", "next.js")


def infer_role_blueprint(target_role):
    """Map a free-text target role to the closest blueprint name."""
    normalized = normalize(target_role)
    if any(word in normalized for word in ["front", "react", "ui", "web"]):
        return "Frontend Engineer"
    if any(word in normalized for word in ["full", "mern", "stack"]):
        return "Full-Stack Engineer"
    if any(word in normalized for word in ["devops", "cloud", "sre", "platform"]):
        return "DevOps / Cloud Engineer"
    if any(word in normalized for word in ["data", "ml", "ai", "machine"]):
        return "Data / ML Engineer"
    if any(word in normalized for word in ["product", "qa", "test"]):
        return "Product / QA Engineer"
    return "Backend Engineer"


def calculate_fit_score(resume_text, required_skills):
    """Return (score_percent, matched_skills, missing_skills).

    Matching is a case-insensitive substring check, exactly as in the
    original single-file app.
    """
    profile = normalize(resume_text)
    matched = [skill for skill in required_skills if skill in profile]
    missing = [skill for skill in required_skills if skill not in profile]
    score = round((len(matched) / max(len(required_skills), 1)) * 100)
    return score, matched, missing


def build_market_snapshot(role_key, ecosystem, experience_level):
    """Build simulated openings for planning purposes.

    These are illustrative examples generated from the blueprint data,
    not real or live vacancies at the named companies.
    """
    blueprint = ROLE_BLUEPRINTS[role_key]
    level_multiplier = _SALARY_BANDS_BDT[experience_level]
    openings = []
    for index, company in enumerate(blueprint["companies"][:3], start=1):
        openings.append(
            {
                "rank": index,
                "company": company,
                "role": f"{role_key} - {ecosystem.split('(')[0].strip()}",
                "salary": f"BDT {level_multiplier[0]:,} - {level_multiplier[1]:,}/month",
                "skills": ", ".join(blueprint["skills"][: 6 + index]),
            }
        )
    return openings
