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
            website="https://MossyMug.com"
        ),
        Lead(
            name="DevSpace Technologies",
            website="https://devspacetechnologies.com"
        ),
        Lead(
            name="Example Business",
            website="TinyTrailMaps.com"
        ),
        Lead(
            name="DevSpace Technologies",
            website="https://OddShelfFinds.com"
        ),
        Lead(
            name="Example Business",
            website="https://QuietYard.com"
        ),
        Lead(
            name="DevSpace Technologies",
            website="https://SnackCompass.com"
        ),
        Lead(
            name="DevSpace Technologies",
            website="https://FixMyCorner.com"
        ),
        Lead(
            name="DevSpace Technologies",
            website="https://PixelPetals.com"
        ),
        Lead(
            name="DevSpace Technologies",
            website="WeekendWorkbench.com"
        ),
        Lead(
            name="DevSpace Technologies",
            website="LocalLunchLedger.com"
        ),
    ]

    return test_leads