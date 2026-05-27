def generate_email(lead, niche_config):
    main_issue = lead.main_issue
    issues = lead.issues.get(main_issue, [])

    issue_text = "\n".join(f"- {issue}" for issue in issues[:3])

    return f"""
Hi,

I was looking at {lead.name}'s website and noticed something that may be costing them {niche_config.pitch_focus}.

A few things stood out:

{issue_text}

I run DevSpace Technologies. We help businesses improve websites so they load faster, work better, and turn more visitors into customers.

Would you be open to me sending over a quick breakdown of what I found?

Best,
Aaron
DevSpace Technologies
"""