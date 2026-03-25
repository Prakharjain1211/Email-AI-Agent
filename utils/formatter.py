def cleanText(text: str) -> str:
    """
    Cleans input text by removing extra whitespace.

    Example:
    "  Hello   World  " -> "Hello World"
    """
    return " ".join(text.split())


def format_email(subject: str, sender_name: str, body: str, userName: str) -> str:
    """
    Formats an email reply by:
    - Cleaning inputs
    - Removing duplicate subject/header
    - Removing duplicate signatures
    - Adding a standard reply structure

    Args:
        subject (str): Original email subject
        sender_name (str): Name of the sender you're replying to
        body (str): Email body content
        userName (str): Your name (sender of reply)

    Returns:
        str: Formatted email string
    """

    # Clean inputs to remove extra spaces
    cleaned_subject = cleanText(subject)
    cleaned_sender = cleanText(sender_name)

    cleaned_user = cleanText(userName)

    # Remove leading/trailing whitespace from body
    cleaned_body = body.strip()

    # Remove a leading "Subject:" line if it exists in the body
    if cleaned_body.lower().startswith("subject:"):
        lines = cleaned_body.splitlines()
        cleaned_body = "\n".join(lines[1:]).strip()

    # Remove duplicate signature if already present
    signature_marker = "Best regards,"
    if signature_marker in cleaned_body:
        cleaned_body = cleaned_body.split(signature_marker)[0].strip()

    # Construct formatted email reply
    formatted_email = (
        f"Subject: Re: {cleaned_subject}\n\n"   # Reply subject
        f"Hi {cleaned_sender},\n\n"            # Greeting
        f"{cleaned_body}\n\n"                 # Main content
        f"Best regards,\n"                    # Signature
        f"{cleaned_user}"
    )

    return formatted_email
