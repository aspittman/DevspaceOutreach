def classify_main_issue(issues: dict) -> str | None:
    priority_order = [
        "bugs",
        "speed",
        "ux",
        "seo",
        "technical",
    ]

    for category in priority_order:
        if issues.get(category):
            return category

    return None