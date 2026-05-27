import requests
from bs4 import BeautifulSoup


def analyze_ux(url: str, cta_words=None, important_pages=None) -> list[str]:
    issues = []

    cta_words = cta_words or ["contact", "book", "schedule", "call", "quote"]
    important_pages = important_pages or ["services", "contact", "about"]

    try:
        response = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(response.text, "html.parser")

        text = soup.get_text(" ").lower()

        if not any(word in text for word in cta_words):
            issues.append("No strong niche-specific call-to-action found")

        links = [
            a.get("href", "").lower()
            for a in soup.find_all("a", href=True)
        ]

        for page in important_pages:
            if not any(page in link for link in links):
                issues.append(f"Missing or hard-to-find page: {page}")

        if not soup.select('a[href^="tel:"]'):
            issues.append("No clickable phone number found")

    except Exception as e:
        issues.append(f"UX scan failed: {e}")

    return issues