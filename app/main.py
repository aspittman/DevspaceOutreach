from scraper.listings import get_businesses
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

print("🚀 BOT STARTING...")

def run():
    print("Running bot...")

    businesses = get_businesses("plumber", "utah")

    print(f"Found {len(businesses)} businesses")

    for lead in businesses:
        print(f"Processing: {lead.name}")
        print("\n" + "=" * 60)
        print(f"Scanning: {lead.name}")
        print(f"Website: {lead.website}")

        lead.issues["seo"] = analyze_seo(lead.website)
        lead.issues["speed"] = analyze_performance(lead.website)
        lead.issues["technical"] = analyze_technical(lead.website)
        lead.issues["bugs"] = analyze_bugs(lead.website)
        lead.issues["ux"] = analyze_ux(lead.website)

        print("\nIssues found:")
        for category, issues in lead.issues.items():
            print(f"- {category}: {issues if issues else 'No issues'}")

        lead.score = calculate_lead_score(lead.issues)
        lead.main_issue = classify_main_issue(lead.issues)
        lead.pitch_angle = select_pitch_angle(lead.main_issue)

        print(f"\nLead score: {lead.score}")
        print(f"Main issue: {lead.main_issue}")
        print(f"Pitch angle: {lead.pitch_angle}")

        if lead.score < 10:
            print(f"Skipping {lead.name}: score too low")
            continue

        lead.email = find_email(lead.website)
        print(f"Email found: {lead.email}")

        if not lead.email:
            print(f"Skipping {lead.name}: no email found")
            continue

        email = generate_email(lead)

        send_email(
            to=lead.email,
            subject=f"Quick note about {lead.website}",
            body=email
        )
if __name__ == "__main__":
    run()