from niches.base import NicheConfig


CONFIG = NicheConfig(
    name="dental",
    search_terms=[
        "dentist",
        "family dentist",
        "pediatric dentist",
        "cosmetic dentist",
    ],
    locations=["utah"],
    sources=["test"],

    cta_words=[
        "appointment",
        "schedule",
        "book",
        "insurance",
        "new patients",
        "call",
    ],

    important_pages=[
        "services",
        "contact",
        "new patients",
        "insurance",
        "about",
    ],

    issue_weights={
        "ux": 30,
        "seo": 25,
        "speed": 20,
        "bugs": 20,
        "technical": 10,
    },

    pitch_focus="more appointment requests and new patient leads"
)