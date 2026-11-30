"""YouTube Channel Scraper: quickstart.

    export SCRAPIER_API_KEY=sk_live_...
    python examples/quickstart.py
"""
from scrapier_youtube_channel_info import YoutubeChannelInfo

client = YoutubeChannelInfo()  # reads SCRAPIER_API_KEY

channel = client.channel_info("MrBeast")[0]
print(channel["stats"])        # subscribers live in here
print(channel["about"])        # description and links
print(len(channel["videos"]), "recent videos")
