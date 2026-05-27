WEIGHTS = {
    "bugs": 30,
    "speed": 25,
    "ux": 20,
    "seo": 15,
    "technical": 10,
}


def calculate_lead_score(issues: dict, weights: dict | None = None) -> int:
    weights = weights or {
        "bugs": 30,
        "speed": 25,
        "ux": 20,
        "seo": 15,
        "technical": 10,
    }

    score = 0

    for category, category_issues in issues.items():
        if category_issues:
            score += weights.get(category, 5)
            score += min(len(category_issues) * 5, 20)

    return min(score, 100)