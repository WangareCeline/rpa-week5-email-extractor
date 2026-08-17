import re
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def extract_email_no_regex(text: str) -> str:
    """Challenge 1: Extract email using string manipulation without RegEx."""
    words = text.split()
    for word in words:
        if "@" in word:
            # Strip common punctuation attached to words at the end of sentences
            cleaned_email = word.strip(".,!?;:()")
            return cleaned_email
    return ""

def extract_email_regex(text: str) -> str:
    """Challenge 2: Extract email using Regular Expressions."""
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    match = re.search(pattern, text)
    return match.group(0) if match else ""

def send_confirmation_email(recipient_email: str):
    """Challenge 3: Send confirmation email using SMTP."""
    # SMTP configuration (replace with your provider's credentials)
    smtp_server = "smtp.gmail.com"
    smtp_port = 587
    sender_email = "your.email@gmail.com"
    sender_password = "your-app-password"  # Use App Password for Gmail

    subject = "Email Extraction Confirmation"
    body = f"""Hello,

This is an automated notification to inform you that your email address ({recipient_email}) was successfully identified and extracted during our RPA workflow process.

If you did not initiate this request, no further action is required.

Best regards,
RPA Automation Team
"""

    msg = MIMEMultipart()
    msg["From"] = sender_email
    msg["To"] = recipient_email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    try:
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.send_message(msg)
            print(f"\n[Challenge 3] Successfully sent email to: {recipient_email}")
    except Exception as e:
        print(f"\n[Challenge 3 Error] Could not send email via SMTP: {e}")
        print("\n--- Email Template Preview ---")
        print(f"To: {recipient_email}\nSubject: {subject}\nBody:\n{body}")

def main():
    print("=" * 50)
    print("          RPA WEEK 5: EMAIL EXTRACTION           ")
    print("=" * 50 + "\n")

    # Prompt user for input sentence
    user_input = input("Enter a sentence containing an email address: ").strip()

    if not user_input or "@" not in user_input:
        print("\n[Error] Invalid input. Please enter a sentence containing an email address.")
        return

    # Challenge 1 Execution
    email_no_regex = extract_email_no_regex(user_input)
    print("\n[Challenge 1 Result - No RegEx]")
    print(f"Extracted Email: {email_no_regex}")

    # Challenge 2 Execution
    email_regex = extract_email_regex(user_input)
    print("\n[Challenge 2 Result - With RegEx]")
    print(f"Extracted Email: {email_regex}")

    # Challenge 3 Execution
    target_email = email_regex or email_no_regex
    if target_email:
        send_confirmation_email(target_email)
    else:
        print("\n[Error] Could not extract a valid email to send notification.")

if __name__ == "__main__":
    main()