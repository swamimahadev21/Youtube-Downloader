import os
import subprocess
from datetime import datetime, timedelta

# YouTube Channel URL
channel_url = "https://www.youtube.com/@learnwithjaspal"

# Output Folder
output_dir = "C:/JaspalDownloads/YouTube"

# Create output folder if not exist
os.makedirs(output_dir, exist_ok=True)

# Download videos uploaded in last 1 day
command = [
    "yt-dlp",
    "--dateafter", (datetime.now() - timedelta(days=1)).strftime('%Y%m%d'),
    "-o", os.path.join(output_dir, "%(title)s.%(ext)s"),
    channel_url
]

subprocess.run(command)
