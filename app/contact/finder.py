import re
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin


EMAIL_REGEX = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"


def find_email(url: str) -> str | None:
    pages_to_check = [
        url,
        urljoin(url, "/contact"),
        urljoin(url, "/contact-us"),
        urljoin(url, "/about"),
    ]

    for page in pages_to_check:
        try:
            response = requests.get(page, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
            emails = re.findall(EMAIL_REGEX, response.text)

            clean_emails = [
                email for email in emails
                if not email.endswith((".png", ".jpg", ".jpeg", ".gif", ".webp"))
            ]

            if clean_emails:
                return clean_emails[0]

            soup = BeautifulSoup(response.text, "html.parser")
            mailto = soup.select_one('a[href^="mailto:"]')

            if mailto:
                return mailto["href"].replace("mailto:", "").split("?")[0]

        except Exception:
            continue

    return None