import requests
from bs4 import BeautifulSoup


def analyze_seo(url: str) -> list[str]:
    issues = []

    try:
        response = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(response.text, "html.parser")

        if not soup.title or not soup.title.string.strip():
            issues.append("Missing page title")

        meta_description = soup.find("meta", attrs={"name": "description"})
        if not meta_description or not meta_description.get("content"):
            issues.append("Missing meta description")

        h1_tags = soup.find_all("h1")
        if len(h1_tags) == 0:
            issues.append("Missing H1 heading")
        elif len(h1_tags) > 1:
            issues.append("Multiple H1 headings found")

        images = soup.find_all("img")
        missing_alt = [img for img in images if not img.get("alt")]
        if len(missing_alt) >= 3:
            issues.append(f"{len(missing_alt)} images missing alt text")

    except Exception as e:
        issues.append(f"SEO scan failed: {e}")

    return issues