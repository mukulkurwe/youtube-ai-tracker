import smtplib
from email.message import EmailMessage

EMAIL_ADDRESS = "mukulkurwe18@gmail.com"
EMAIL_PASSWORD = "naib ebyl crfd gbjc" # Spaces are sometimes fine, but let's try with spaces first as provided
RECIPIENT_EMAIL = "mukulkurwe18@gmail.com"

msg = EmailMessage()
msg['Subject'] = 'Test Email from Python Script'
msg['From'] = EMAIL_ADDRESS
msg['To'] = RECIPIENT_EMAIL
msg.set_content('This is a test email to verify that the SMTP connection is working.', subtype='html')

print("Attempting to connect to smtp.gmail.com on port 465...")
try:
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        # server.set_debuglevel(1) # Enable to see SMTP dialog
        print("Connected! Attempting login...")
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD.replace(" ", "")) # Remove spaces just in case
        print("Login successful! Sending message...")
        server.send_message(msg)
        print("Message sent successfully!")
except Exception as e:
    print(f"Failed to send email: {e}")
