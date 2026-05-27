import requests
from bs4 import BeautifulSoup
from urllib.parse import quote_plus, urlparse, parse_qs

from models.lead import Lead


def clean_yp_website_url(href: str) -> str | None:
    if not href:
        return None

    # Sometimes Yellow Pages uses redirect URLs with a "url=" parameter
    parsed = urlparse(href)
    query = parse_qs(parsed.query)

    if "url" in query:
        return query["url"][0]

    if href.startswith("http"):
        return href

    return None


def get_yellowpages_businesses(search_term: str, location: str, max_results: int = 20) -> list[Lead]:
    leads = []

    search = quote_plus(search_term)
    loc = quote_plus(location)

    url = f"https://www.yellowpages.com/search?search_terms={search}&geo_location_terms={loc}"

    print(f"Searching Yellow Pages: {url}")

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers, timeout=15)
    print(f"Yellow Pages status: {response.status_code}")
    print(f"HTML length: {len(response.text)}")
    print(response.text[:500])

    soup = BeautifulSoup(response.text, "html.parser")

    results = soup.select(".result")
    print(f"Raw result count: {len(results)}")
    
    for result in results[:max_results]:
        name_tag = result.select_one(".business-name")
        website_tag = result.select_one("a.track-visit-website")

        if not name_tag or not website_tag:
            continue

        name = name_tag.get_text(" ", strip=True)
        website = clean_yp_website_url(website_tag.get("href"))

        if not website:
            continue

        leads.append(
            Lead(
                name=name,
                website=website
            )
        )

    return leads