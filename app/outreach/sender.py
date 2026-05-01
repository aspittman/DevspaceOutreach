def send_email(to: str, subject: str, body: str) -> None:
    print("\n" + "=" * 60)
    print("EMAIL READY")
    print("=" * 60)
    print(f"To: {to}")
    print(f"Subject: {subject}")
    print(body)
    print("=" * 60 + "\n")