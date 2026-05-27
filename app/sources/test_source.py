from models.lead import Lead


def get_test_businesses(niche_config, location):
    return [
        Lead(
            name=f"Test {niche_config.name.title()} Business",
            website="https://example.com"
        ),
        Lead(
            name="DevSpace Technologies",
            website="https://devspacetechnologies.com"
        ),
    ]