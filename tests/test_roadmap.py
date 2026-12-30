from roadmap import build_roadmap


def test_build_roadmap_uses_missing_skills_in_order():
    gaps = [f"skill{i}" for i in range(1, 10)]
    roadmap = build_roadmap(gaps, "Backend Engineer")
    assert list(roadmap) == [
        "Month 1 - Foundation",
        "Month 2 - Production Skills",
        "Month 3 - Hiring Sprint",
    ]
    assert "skill1, skill2, skill3" in roadmap["Month 1 - Foundation"][0]
    assert "skill4, skill5, skill6" in roadmap["Month 2 - Production Skills"][0]
    assert "skill7, skill8, skill9" in roadmap["Month 3 - Hiring Sprint"][0]
    assert all(len(actions) == 3 for actions in roadmap.values())


def test_build_roadmap_no_gaps_uses_defaults():
    roadmap = build_roadmap([], "Frontend Engineer")
    assert "portfolio polish" in roadmap["Month 1 - Foundation"][0]


def test_build_roadmap_few_gaps_reuses_first_gaps():
    roadmap = build_roadmap(["docker"], "DevOps / Cloud Engineer")
    assert "docker" in roadmap["Month 1 - Foundation"][0]
    assert "docker" in roadmap["Month 2 - Production Skills"][0]
    assert "docker" in roadmap["Month 3 - Hiring Sprint"][0]
