import requests
from bs4 import BeautifulSoup
from urllib.parse import quote_plus, urlparse
from models.lead import Lead
from urllib.parse import quote_plus, urlparse, parse_qs, unquote


def is_valid_business_site(url: str) -> bool:
    blocked_domains = [
        "google.com",
        "facebook.com",
        "instagram.com",
        "yelp.com",
        "yellowpages.com",
        "healthgrades.com",
        "zocdoc.com",
        "linkedin.com",
        "mapquest.com",
    ]

    domain = urlparse(url).netloc.lower()

    return not any(blocked in domain for blocked in blocked_domains)


def clean_search_result_url(url: str) -> str | None:
    if not url:
        return None

    if url.startswith("//duckduckgo.com/l/"):
        url = "https:" + url

    parsed = urlparse(url)

    if "duckduckgo.com" in parsed.netloc:
        query = parse_qs(parsed.query)
        if "uddg" in query:
            return unquote(query["uddg"][0])

    if url.startswith("http"):
        return url

    return None


def get_google_search_businesses(search_term: str, location: str, max_results: int = 10) -> list[Lead]:
    """
    MVP search-source placeholder.

    This currently uses DuckDuckGo HTML results because direct Google scraping
    is likely to get blocked. Later you can replace this with SerpAPI or
    Google Custom Search API.
    """

    leads = []

    query = f'{search_term} "{location}" website'
    encoded_query = quote_plus(query)

    url = f"https://duckduckgo.com/html/?q={encoded_query}"

    print(f"Searching web: {query}")

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.get(url, headers=headers, timeout=15)
    except Exception as e:
        print(f"Search request failed: {e}")
        return leads

    soup = BeautifulSoup(response.text, "html.parser")

    results = soup.select(".result")

    for result in results[:max_results]:
        link = result.select_one("a.result__a")

        if not link:
            continue

        name = link.get_text(" ", strip=True)
        website = clean_search_result_url(link.get("href"))

        if not website:
            continue

        if not is_valid_business_site(website):
            continue

        leads.append(
            Lead(
                name=name,
                website=website
            )
        )

    return leads