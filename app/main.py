from scraper.listings import get_businesses
from analyzer.seo import analyze_seo
from contact.finder import find_email
from outreach.generator import generate_email
from outreach.sender import send_email

def run():
    businesses = get_businesses("plumber", "utah")

    for biz in businesses:
        print(f"Processing: {biz.name}")

        biz.issues = analyze_seo(biz.website)

        if not biz.issues:
            continue

        biz.email = find_email(biz.website)

        if not biz.email:
            continue

        email = generate_email(biz)
        send_email(biz.email, email)

if __name__ == "__main__":
    run()