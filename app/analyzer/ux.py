import requests
from bs4 import BeautifulSoup


def analyze_ux(url: str) -> list[str]:
    issues = []

    try:
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")

        text = soup.get_text(" ").lower()

        cta_words = ["contact", "book", "schedule", "call", "quote", "estimate", "buy"]
        if not any(word in text for word in cta_words):
            issues.append("No obvious call-to-action found")

        phone_links = soup.select('a[href^="tel:"]')
        if not phone_links:
            issues.append("No clickable phone number found")

        forms = soup.find_all("form")
        if not forms:
            issues.append("No contact form found")

    except Exception as e:
        issues.append(f"Could not analyze UX: {str(e)}")

    return issues