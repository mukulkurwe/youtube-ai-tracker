import os
import smtplib
from email.message import EmailMessage
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

# You can define these in a .env file locally, or in Github Action Secrets
EMAIL_ADDRESS = os.environ.get("SENDER_EMAIL", "mukulkurwe18@gmail.com")
EMAIL_PASSWORD = os.environ.get("SENDER_APP_PASSWORD", "naib ebyl crfd gbjc")
RECIPIENT_EMAIL = os.environ.get("RECIPIENT_EMAIL", "mukulkurwe18@gmail.com")

def format_email_body(outliers):
    """Generates an HTML report of the outperforming videos with a premium design."""
    if not outliers:
        return """
        <div style="font-family: 'Helvetica Neue', Arial, sans-serif; text-align: center; padding: 40px; background: #fdfdfd; border-radius: 12px; border: 1px solid #eaeaea;">
            <h2 style="color: #333;">No Outliers Found Today &#128564;</h2>
            <p style="color: #666; font-size: 16px;">We checked your niches, but no videos significantly outperformed their channel average recently.</p>
        </div>
        """

    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet">
    </head>
    <body style="margin: 0; padding: 0; background-color: #0f172a; font-family: 'Inter', Helvetica, Arial, sans-serif; color: #f8fafc;">
        <div style="max-width: 600px; margin: 0 auto; background-color: #1e293b; padding: 30px; border-radius: 16px; margin-top: 20px; margin-bottom: 20px; box-shadow: 0 10px 25px rgba(0,0,0,0.5);">
            <div style="text-align: center; margin-bottom: 30px; padding-bottom: 20px; border-bottom: 1px solid #334155;">
                <h1 style="margin: 0; font-size: 28px; font-weight: 800; background: linear-gradient(90deg, #38bdf8, #818cf8); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">&#128640; Outlier Alert</h1>
                <p style="color: #94a3b8; font-size: 15px; margin-top: 10px;">The following videos are crushing their channel's average views!</p>
            </div>
    """

    for video in outliers:
        html += f"""
            <div style="background-color: #0f172a; border: 1px solid #334155; border-radius: 12px; overflow: hidden; margin-bottom: 25px;">
                <a href="{video['link']}" style="display: block;">
                    <img src="{video['thumbnail']}" style="width: 100%; height: auto; display: block; border-bottom: 1px solid #334155;" alt="Thumbnail">
                </a>
                <div style="padding: 20px;">
                    <div style="display: inline-block; background: linear-gradient(90deg, #ec4899, #f43f5e); color: white; padding: 4px 10px; border-radius: 20px; font-size: 12px; font-weight: 600; margin-bottom: 10px;">
                        {video['multiplier']}x OUTLIER
                    </div>
                    <h2 style="margin: 0 0 10px 0; font-size: 18px; line-height: 1.4;">
                        <a href="{video['link']}" style="color: #f8fafc; text-decoration: none; font-weight: 600;">{video['title']}</a>
                    </h2>
                    <div style="color: #94a3b8; font-size: 14px; margin-bottom: 5px;">
                        <span style="color: #cbd5e1;">Channel:</span> <a href="{video['channel_link']}" style="color: #38bdf8; text-decoration: none;">{video['channel_name']}</a>
                    </div>
                    <div style="color: #94a3b8; font-size: 14px; margin-bottom: 5px;">
                        <span style="color: #cbd5e1;">Views:</span> {video['views']:,} <span style="font-size: 12px; opacity: 0.7;">(Usually avg {video['channel_avg_views']:,})</span>
                    </div>
                    <div style="color: #64748b; font-size: 12px; margin-top: 15px;">
                        Published {video['published_date']}
                    </div>
                </div>
            </div>
        """
        
    html += """
            <div style="text-align: center; margin-top: 30px; padding-top: 20px; border-top: 1px solid #334155;">
                <p style="color: #64748b; font-size: 13px; margin: 0;">Sent automatically by your custom AI Tracker.</p>
            </div>
        </div>
    </body>
    </html>
    """
    return html

def send_email(outliers):
    """Sends the formatted HTML email via Gmail SMTP."""
    if EMAIL_PASSWORD == "your_app_password":
        print("Warning: Email credentials not configured. Skipping email send.")
        print("Formatted HTML Report length:", len(format_email_body(outliers)))
        return
        
    msg = EmailMessage()
    msg['Subject'] = f'YouTube Competitor Analysis - {datetime.now().strftime("%B %d, %Y")}'
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = RECIPIENT_EMAIL

    html_content = format_email_body(outliers)
    msg.set_content(html_content, subtype='html')

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD.replace(" ", ""))
            server.send_message(msg)
        print("Successfully sent the outlier report email!")
    except Exception as e:
        print(f"Failed to send email: {e}")

if __name__ == "__main__":
    # Test data
    test_outliers = [
        {
            "title": "50+ Best AI Tools for Productivity",
            "link": "https://youtube.com",
            "thumbnail": "",
            "views": 500000,
            "channel_avg_views": 50000,
            "multiplier": 10.0,
            "channel_name": "Test Channel",
            "channel_link": "https://youtube.com/@test",
            "published_date": "10 hours ago"
        }
    ]
    html = format_email_body(test_outliers)
    print("Email HTML Generated:")
    print(html)
