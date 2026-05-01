import requests
import time


def analyze_performance(url: str) -> list[str]:
    issues = []

    try:
        start = time.time()
        response = requests.get(url, timeout=15, headers={"User-Agent": "Mozilla/5.0"})
        load_time = time.time() - start

        if load_time > 3:
            issues.append(f"Homepage took {load_time:.2f} seconds to respond")

        size_kb = len(response.content) / 1024
        if size_kb > 2000:
            issues.append(f"Homepage is large: {size_kb:.0f} KB")

    except Exception as e:
        issues.append(f"Performance scan failed: {e}")

    return issues