def select_pitch_angle(main_issue: str | None) -> str:
    if main_issue == "speed":
        return "website speed optimization"

    if main_issue == "seo":
        return "SEO cleanup and visibility improvement"

    if main_issue == "bugs":
        return "website bug fix and reliability improvement"

    if main_issue == "ux":
        return "conversion and user experience improvement"

    if main_issue == "technical":
        return "technical website cleanup"

    return "website improvement"