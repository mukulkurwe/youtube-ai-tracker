from email_service import send_email

def run_demo():
    print("Preparing demo outlier data...")
    test_outliers = [
        {
            "title": "I automated my entire YouTube channel in 24 hours (No Code)",
            "link": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            "thumbnail": "https://i.ytimg.com/vi/dQw4w9WgXcQ/maxresdefault.jpg",
            "views": 450000,
            "channel_avg_views": 32000,
            "multiplier": 14.06,
            "channel_name": "Automation Master",
            "channel_link": "https://www.youtube.com/@automationmaster",
            "published_date": "2 days ago"
        },
        {
            "title": "7 AI Tools that actually save you time in 2026",
            "link": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            "thumbnail": "https://i.ytimg.com/vi/dQw4w9WgXcQ/maxresdefault.jpg",
            "views": 125000,
            "channel_avg_views": 40000,
            "multiplier": 3.12,
            "channel_name": "Startup Ideas",
            "channel_link": "https://www.youtube.com/@startupideas",
            "published_date": "4 hours ago"
        }
    ]
    
    print("Triggering email delivery...")
    send_email(test_outliers)
    print("Demo complete!")

if __name__ == "__main__":
    run_demo()
