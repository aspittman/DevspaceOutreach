from niches.base import NicheConfig


CONFIG = NicheConfig(
    name="chiropractic",

    search_terms=[
        "chiropractor",
        "chiropractic clinic",
        "back pain chiropractor",
        "neck pain chiropractor",
        "sports chiropractor",
        "family chiropractor",
    ],

    locations=["utah"],

    sources=["google_search"],

    cta_words=[
        "appointment",
        "schedule",
        "book",
        "call",
        "consultation",
        "new patients",
        "pain relief",
    ],

    important_pages=[
        "services",
        "contact",
        "new patients",
        "about",
        "insurance",
        "conditions",
    ],

    issue_weights={
        "ux": 30,
        "seo": 25,
        "speed": 25,
        "bugs": 20,
        "technical": 10,
    },

    pitch_focus="more appointment requests and new patient leads"
)