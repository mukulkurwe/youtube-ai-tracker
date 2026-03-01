import os
import requests
import urllib.parse
from datetime import datetime
import time

# ScrapingDog API key
API_KEY = "69a40d77457dba8a830dac18"
BASE_URL = "https://api.scrapingdog.com/youtube/search"

# Target search queries to discover competitors
SEARCH_QUERIES = ["AI tools", "no code", "automation", "startup ideas"]

def parse_views(views_str):
    """Parses a view string like '11,110 views' or '1.5M views' into an integer."""
    if not views_str:
        return 0
    s = views_str.replace(" views", "").replace(",", "").strip()
    if 'K' in s:
        return int(float(s.replace('K', '')) * 1000)
    if 'M' in s:
        return int(float(s.replace('M', '')) * 1000000)
    try:
        return int(s)
    except ValueError:
        return 0

def is_recent(published_date):
    """Check if the video was published within roughly the last 7 days."""
    if not published_date:
        return False
    lower = published_date.lower()
    
    # Matches hours, minutes, and "X days ago" where X is 1 through 7
    if "hour" in lower or "minute" in lower:
        return True
        
    for i in range(1, 8):
        if f"{i} day" in lower:
            return True
            
    return False

def search_youtube(query):
    """Hits the ScrapingDog YouTube Search API."""
    url = f"{BASE_URL}?api_key={API_KEY}&search_query={urllib.parse.quote(query)}"
    try:
        response = requests.get(url, timeout=30)
        if response.status_code == 200:
            return response.json()
        print(f"Error searching for '{query}': {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Exception searching for '{query}': {e}")
    return {}

def get_channel_average_views(channel_name):
    """Fetches recent videos for a channel and calculates their average views."""
    data = search_youtube(channel_name)
    videos = data.get("video_results", [])
    
    # Filter videos that actually belong to the channel
    channel_videos = []
    
    # Sometimes there's a specific 'latest_from_...' shelf. Let's look for it.
    for key in data.keys():
        if key.startswith("latest_from_"):
             channel_videos = data[key]
             break

    if not channel_videos:
        for v in videos:
            if v.get("channel", {}).get("name", "").lower() == channel_name.lower():
                channel_videos.append(v)
            if len(channel_videos) >= 10:
                break
                
    if not channel_videos:
        return 0

    total_views = 0
    count = 0
    for v in channel_videos[:10]: # Take up to 10 most recent
        views = parse_views(str(v.get("views", "0")))
        if views > 0:
            total_views += views
            count += 1
            
    if count == 0:
        return 0
    return total_views / count

def find_outperforming_videos():
    print(f"Starting YouTube Outlier Analysis at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    recent_videos = []
    
    # 1. Discover recent videos from target niches
    for query in SEARCH_QUERIES:
        print(f"Searching for videos matching: {query}")
        data = search_youtube(query)
        for video in data.get("video_results", []):
            pub_date = video.get("published_date", "")
            if is_recent(pub_date):
                recent_videos.append({
                    "title": video.get("title"),
                    "link": video.get("link"),
                    "views": parse_views(str(video.get("views", "0"))),
                    "published_date": pub_date,
                    "channel_name": video.get("channel", {}).get("name"),
                    "channel_link": video.get("channel", {}).get("link"),
                    "thumbnail": video.get("thumbnail", {}).get("static", "")
                })
        time.sleep(1) # Be nice to the API
        
    # Deduplicate videos based on link
    unique_videos = {v["link"]: v for v in recent_videos}.values()
    print(f"Found {len(unique_videos)} unique videos published in the last 24h across all keywords.")

    outperformers = []
    
    # Cache channel averages to avoid redundant API calls
    channel_averages = {}
    
    # 2. Check each video against its channel's average
    for video in unique_videos:
        channel_name = video["channel_name"]
        if not channel_name:
            continue
            
        print(f"Analyzing channel: {channel_name}...")
            
        if channel_name not in channel_averages:
            avg_views = get_channel_average_views(channel_name)
            channel_averages[channel_name] = avg_views
            time.sleep(1) # Be nice to the API
            
        avg_views = channel_averages[channel_name]
        print(f"  --> Channel Avg: {avg_views:.0f} views. Video: '{video['title']}' has {video['views']} views.")
        
        # Outperformance criteria: views > channel average
        # Also ensure avg_views > 0 to avoid dividing by zero or flagging brand new channels with 10 views
        if avg_views > 0 and video["views"] > avg_views:
            multiplier = round(video["views"] / avg_views, 2)
            print(f"  --> OUTPERFORMER FOUND: '{video['title']}' ({video['views']} views vs avg {round(avg_views)} views) - {multiplier}x multiplier!")
            
            video["channel_avg_views"] = round(avg_views)
            video["multiplier"] = multiplier
            outperformers.append(video)
            
    return sorted(outperformers, key=lambda x: x["multiplier"], reverse=True)

if __name__ == "__main__":
    outliers = find_outperforming_videos()
    print(f"\nTotal outperformers found: {len(outliers)}")
    for out in outliers:
         print(f"{out['multiplier']}x - {out['title']} - {out['link']}")
