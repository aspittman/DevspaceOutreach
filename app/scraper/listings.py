from models.lead import Lead


def get_businesses(niche: str = "plumber", location: str = "utah") -> list[Lead]:
    """
    Temporary starter version.

    Later this function will scrape real business listings.
    For now, it returns test leads so the rest of the bot can run.
    """

    test_leads = [
        Lead(
            name="Example Business",
            website="https://example.com"
        ),
        Lead(
            name="DevSpace Technologies",
            website="https://devspacetechnologies.com"
        ),
    ]

    return test_leads