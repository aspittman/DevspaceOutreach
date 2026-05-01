import requests


def analyze_technical(url: str) -> list[str]:
    issues = []

    try:
        if not url.startswith("https://"):
            issues.append("Website is not using HTTPS URL")

        response = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})

        if response.status_code >= 400:
            issues.append(f"Homepage returned status code {response.status_code}")

        security_headers = [
            "content-security-policy",
            "strict-transport-security",
            "x-frame-options",
        ]

        headers_lower = {k.lower(): v for k, v in response.headers.items()}

        missing = [
            header for header in security_headers
            if header not in headers_lower
        ]

        if missing:
            issues.append(f"Missing common security headers: {', '.join(missing)}")

    except Exception as e:
        issues.append(f"Technical scan failed: {e}")

    return issues