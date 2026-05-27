import os
import requests
from urllib.parse import urlparse


def get_domain(url: str) -> str | None:
    if not url:
        return None

    parsed = urlparse(url)
    domain = parsed.netloc or parsed.path
    return domain.replace("www.", "").lower().strip("/")


def save_lead_to_crm(lead, niche_config, location: str):
    crm_api_url = os.getenv("CRM_API_URL")
    crm_api_secret = os.getenv("CRM_API_SECRET")

    if not crm_api_url or not crm_api_secret:
        print("CRM not configured. Missing CRM_API_URL or CRM_API_SECRET.")
        return None

    main_issues = []
    for category, issues in lead.issues.items():
        for issue in issues:
            main_issues.append(f"{category}: {issue}")

    payload = {
        "source_bot": "website",
        "company": {
            "name": lead.name,
            "website": lead.website,
            "domain": get_domain(lead.website),
            "industry": niche_config.name,
            "city": location,
            "state": "UT",
        },
        "contact": {
            "email": lead.email
        } if lead.email else None,
        "lead": {
            "lead_type": "website_outreach",
            "score": lead.score,
            "summary": f"{lead.name} has website issues. Main issue: {lead.main_issue}. Pitch angle: {lead.pitch_angle}.",
            "pain_points": main_issues[:10],
        },
        "metadata": {
            "main_issue": lead.main_issue,
            "pitch_angle": lead.pitch_angle,
            "issues": lead.issues,
            "location": location,
        }
    }

    response = requests.post(
        crm_api_url,
        json=payload,
        headers={
            "Authorization": f"Bearer {crm_api_secret}",
            "Content-Type": "application/json",
        },
        timeout=20,
    )

    if response.status_code >= 400:
        print(f"CRM save failed: {response.status_code} {response.text}")
        return None

    data = response.json()
    print(f"Saved to CRM: {data.get('action')} lead_id={data.get('lead_id')}")
    return data