from scoring import (
    ROLE_BLUEPRINTS,
    build_market_snapshot,
    calculate_fit_score,
    infer_role_blueprint,
    normalize,
)


def test_normalize_lowercases_and_canonicalises():
    assert normalize("NodeJS and NextJS") == "node.js and next.js"
    assert normalize(None) == ""
    assert normalize("") == ""


def test_infer_role_blueprint_known_roles():
    assert infer_role_blueprint("React Developer") == "Frontend Engineer"
    assert infer_role_blueprint("MERN stack developer") == "Full-Stack Engineer"
    assert infer_role_blueprint("DevOps Engineer") == "DevOps / Cloud Engineer"
    assert infer_role_blueprint("Data Analyst") == "Data / ML Engineer"
    assert infer_role_blueprint("QA Engineer") == "Product / QA Engineer"
    assert infer_role_blueprint("Backend Engineer") == "Backend Engineer"
    assert infer_role_blueprint("") == "Backend Engineer"


def test_calculate_fit_score_full_match():
    skills = ROLE_BLUEPRINTS["Backend Engineer"]["skills"]
    score, matched, missing = calculate_fit_score(", ".join(skills), skills)
    assert score == 100
    assert matched == skills
    assert missing == []


def test_calculate_fit_score_no_match_and_partial():
    score, matched, missing = calculate_fit_score("cooking and gardening", ["python", "docker"])
    assert (score, matched, missing) == (0, [], ["python", "docker"])
    score, matched, missing = calculate_fit_score("I use Python daily", ["python", "docker"])
    assert (score, matched, missing) == (50, ["python"], ["docker"])


def test_calculate_fit_score_empty_requirements():
    assert calculate_fit_score("python", []) == (0, [], [])


def test_build_market_snapshot_shape_and_salary():
    openings = build_market_snapshot(
        "Backend Engineer",
        "Fintech Startups (bKash, Nagad, Upay)",
        "Junior Developer (1-2 years)",
    )
    assert len(openings) == 3
    assert openings[0]["rank"] == 1
    assert openings[0]["company"] == "bKash"
    assert openings[0]["role"] == "Backend Engineer - Fintech Startups"
    assert openings[0]["salary"] == "BDT 45,000 - 80,000/month"
    assert "python" in openings[0]["skills"]
