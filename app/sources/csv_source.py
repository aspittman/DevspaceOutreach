import csv
from models.lead import Lead


def get_csv_businesses(file_path: str):
    leads = []

    with open(file_path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            name = row.get("name")
            website = row.get("website")

            if not name or not website:
                continue

            leads.append(
                Lead(
                    name=name.strip(),
                    website=website.strip()
                )
            )

    return leads