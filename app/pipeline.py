from sources.test_source import get_test_businesses
from sources.csv_source import get_csv_businesses
from sources.yellowpages_source import get_yellowpages_businesses
from sources.google_search_source import get_google_search_businesses
from crm.client import save_lead_to_crm

from analyzer.seo import analyze_seo
from analyzer.performance import analyze_performance
from analyzer.technical import analyze_technical
from analyzer.bugs import analyze_bugs
from analyzer.ux import analyze_ux
from analyzer.classifier import classify_main_issue

from scoring.lead_score import calculate_lead_score
from outreach.pitch_selector import select_pitch_angle
from outreach.generator import generate_email
from outreach.sender import send_email
from contact.finder import find_email


def get_source_leads(niche_config, location):
    leads = []

    if "test" in niche_config.sources:
        leads.extend(get_test_businesses(niche_config, location))

    if "csv" in niche_config.sources:
        file_path = f"data/{niche_config.name}_{location}.csv"

        import os
        if os.path.exists(file_path):
            leads.extend(get_csv_businesses(file_path))
        else:
            print(f"CSV file not found: {file_path}")

    if "yellowpages" in niche_config.sources:
        for search_term in niche_config.search_terms:
            leads.extend(
                get_yellowpages_businesses(
                    search_term=search_term,
                    location=location,
                    max_results=10
                )
            )

    if "google_search" in niche_config.sources:
        for search_term in niche_config.search_terms:
            leads.extend(
                get_google_search_businesses(
                    search_term=search_term,
                    location=location,
                    max_results=10
                )
            )

    return dedupe_leads(leads)


def dedupe_leads(leads):
    seen = set()
    unique = []

    for lead in leads:
        key = lead.website.lower().rstrip("/")

        if key in seen:
            continue

        seen.add(key)
        unique.append(lead)

    return unique


def run_pipeline(niche_config, location):
    print(f"Running DevSpace outreach bot")
    print(f"Niche: {niche_config.name}")
    print(f"Location: {location}")

    leads = get_source_leads(niche_config, location)

    print(f"Found {len(leads)} leads")

    for lead in leads:
        print("\n" + "=" * 60)
        print(f"Scanning: {lead.name}")
        print(f"Website: {lead.website}")

        lead.issues["seo"] = analyze_seo(lead.website)
        lead.issues["speed"] = analyze_performance(lead.website)
        lead.issues["technical"] = analyze_technical(lead.website)
        lead.issues["bugs"] = analyze_bugs(lead.website)
        lead.issues["ux"] = analyze_ux(
            lead.website,
            cta_words=niche_config.cta_words,
            important_pages=niche_config.important_pages,
        )

        lead.score = calculate_lead_score(
            lead.issues,
            weights=niche_config.issue_weights
        )

        lead.main_issue = classify_main_issue(lead.issues)
        lead.pitch_angle = select_pitch_angle(lead.main_issue)

        print(f"Score: {lead.score}")
        print(f"Main issue: {lead.main_issue}")
        print(f"Pitch: {lead.pitch_angle}")

        if lead.score < 40:
            print("Skipping: score too low")
            continue

        if lead.score >= 40:
            save_lead_to_crm(
            lead=lead,
            niche_config=niche_config,
            location=location
    )

        lead.email = find_email(lead.website)

        if not lead.email:
            print("Qualified lead, but no email found. Manual contact lookup needed.")
            continue

        email = generate_email(
            lead=lead,
            niche_config=niche_config
        )

        send_email(
            to=lead.email,
            subject=f"Quick note about {lead.website}",
            body=email
        )