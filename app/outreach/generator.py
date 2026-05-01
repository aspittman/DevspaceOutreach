def generate_email(lead):
    main_issue = lead.main_issue
    issues = lead.issues.get(main_issue, [])

    issue_text = "\n".join(f"- {issue}" for issue in issues[:3])

    return f"""
Hi,

I was looking at {lead.name}'s website and noticed a few things that may be hurting performance:

{issue_text}

I run DevSpace Technologies, and we help businesses improve websites so they load faster, work better, and convert more visitors into leads.

Would you be open to me sending over a quick breakdown of what I found?

Best,
Aaron
DevSpace Technologies
"""