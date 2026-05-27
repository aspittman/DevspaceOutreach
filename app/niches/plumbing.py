from niches.base import NicheConfig


CONFIG = NicheConfig(
    name="plumbing",
    search_terms=[
        "plumber",
        "emergency plumber",
        "drain cleaning",
        "water heater repair",
    ],
    locations=["utah"],
    sources=["test"],

    cta_words=[
        "call",
        "quote",
        "estimate",
        "emergency",
        "schedule",
        "service",
    ],

    important_pages=[
        "services",
        "contact",
        "emergency plumbing",
        "water heater",
        "drain cleaning",
    ],

    issue_weights={
        "bugs": 30,
        "speed": 30,
        "ux": 25,
        "seo": 20,
        "technical": 10,
    },

    pitch_focus="more local plumbing calls and quote requests"
)