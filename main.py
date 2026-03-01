import os
from dotenv import load_dotenv
from youtube_scraper import find_outperforming_videos
from email_service import send_email

load_dotenv()

def main():
    print("Starting the YouTube Competitor Tracker pipeline...")
    
    # 1. Scrape YouTube and find the outliers
    outliers = find_outperforming_videos()
    
    # 2. Print summary to the console
    print(f"\n--- SCRAPING COMPLETE ---")
    print(f"Total outperforming videos found today: {len(outliers)}")
    for out in outliers:
        safe_title = out['title'].encode('ascii', 'ignore').decode('ascii')
        print(f"[{out['multiplier']}x] {out['channel_name']}: {safe_title}")
        
    # 3. Send email report (even if 0 found, so the user knows the script ran)
    print("\nSending email report...")
    send_email(outliers)
    print("Pipeline complete!")

if __name__ == "__main__":
    main()
