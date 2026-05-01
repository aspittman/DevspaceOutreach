import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin


def analyze_bugs(url: str) -> list[str]:
    issues = []

    try:
        response = requests.get(url, timeout=10)

        if response.status_code >= 400:
            issues.append(f"Homepage returns HTTP {response.status_code}")

        soup = BeautifulSoup(response.text, "html.parser")

        forms = soup.find_all("form")
        for form in forms:
            if not form.get("action"):
                issues.append("A form appears to be missing an action URL")

        links = soup.find_all("a", href=True)
        broken_count = 0

        for link in links[:20]:
            href = link["href"]
            full_url = urljoin(url, href)

            try:
                r = requests.head(full_url, timeout=5, allow_redirects=True)
                if r.status_code >= 400:
                    broken_count += 1
            except Exception:
                broken_count += 1

        if broken_count >= 3:
            issues.append(f"Found {broken_count} potentially broken links")

    except Exception as e:
        issues.append(f"Could not fully scan site: {str(e)}")

    return issues