import os

def create_local_scheduler():
    bat_content = f"""@echo off
cd /d "{os.getcwd()}"
python main.py
pause
"""
    with open("run_scraper.bat", "w") as f:
        f.write(bat_content)
        
    print(f"Created run_scraper.bat at {os.getcwd()}")
    print("To run this every day at 3:45 PM on Windows:")
    print("1. Open 'Task Scheduler' from the Start Menu.")
    print("2. Click 'Create Basic Task...'")
    print("3. Name it 'YouTube Outlier Tracker'")
    print("4. Trigger: Daily -> Start time: 3:45:00 PM")
    print("5. Action: Start a program")
    print(f"6. Program/script: '{os.path.join(os.getcwd(), 'run_scraper.bat')}'")
    print("7. Finish and save!")

if __name__ == "__main__":
    create_local_scheduler()
