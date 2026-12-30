"""Pure 90-day roadmap builder for Dhaka TechMatch."""

from scoring import ROLE_BLUEPRINTS


def build_roadmap(missing_skills, role_key):
    """Return a month-by-month roadmap dict from the skill gaps."""
    primary_gaps = missing_skills[:9] or ["portfolio polish", "interview practice", "system design basics"]
    projects = ROLE_BLUEPRINTS[role_key]["projects"]
    return {
        "Month 1 - Foundation": [
            f"Close fundamentals gaps: {', '.join(primary_gaps[:3])}.",
            "Refresh GitHub profile, README writing, and deployment workflow.",
            f"Mini project: {projects[0]} with clean commits and API documentation.",
        ],
        "Month 2 - Production Skills": [
            f"Practice advanced topics: {', '.join(primary_gaps[3:6] or primary_gaps[:3])}.",
            "Add tests, logging, validation, and security-minded defaults.",
            f"Portfolio project: {projects[1]} with CI-ready structure.",
        ],
        "Month 3 - Hiring Sprint": [
            f"Target final gaps: {', '.join(primary_gaps[6:9] or primary_gaps[:3])}.",
            "Prepare STAR stories, mock interviews, and localized salary expectations.",
            f"Capstone: {projects[2]} deployed with a short technical case study.",
        ],
    }
