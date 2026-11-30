import smtplib
from email.message import EmailMessage


def send_mail(recipient_email, Subject, body):    
    # Define email details
    sender_email = "rupesh115511@gmail.com"
    sender_password = "nvck xzao extr perk"  # Replace with your actual password or app password
    # recipient_email = "rup21212121@gmail.com" 

    # Create the message
    msg = EmailMessage()
    msg.set_content(body)
    msg["Subject"] = Subject
    msg["From"] = sender_email
    msg["To"] = recipient_email

    # Connect to the SMTP server and send
    try:
        # Use port 465 for SMTP_SSL, or port 587 for STARTTLS
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.ehlo()
            server.starttls()  # Upgrade the insecure connection to TLS
            server.ehlo()
            server.login(sender_email, sender_password)
            server.send_message(msg)
        return "Email sent hela bo!"
    except Exception as e:
        return f"Failed to send email: {e}"











# from email.message import EmailMessage
# import smtplib

# # 1. Create the email message
# msg = EmailMessage()
# msg["Subject"] = "Test Email from Python"
# msg["From"] = "rupesh115511@gmail.com"
# msg["To"] = "rup21212121@gmail.com"
# msg.set_content("Hello! This is a plain-text email sent using Python.")

# # 2. Connect to the SMTP server and send
# smtp_server = "smtp.gmail.com"
# port = 465  # Standard SSL port
# sender_email = "rupesh115511@gmail.com"
# app_password = "nvck xzao extr perk"

# with smtplib.SMTP_SSL(smtp_server, port) as server:
#   server.login(sender_email, app_password)
#   server.send_message(msg)
#   print("Email sent hela je!")
