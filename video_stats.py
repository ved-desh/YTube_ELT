import requests
import json
import os
from dotenv import load_dotenv

from urllib3 import response

CHANNEL_HANDLE = 'MrBeast'


load_dotenv(dotenv_path="./.env")
API_KEY = os.getenv("API_KEY")


def get_playlist_id(channel_handle):
    try:
        url = f"https://youtube.googleapis.com/youtube/v3/channels?part=contentDetails&forHandle={channel_handle}&key={API_KEY}"
        response = requests.get(url)
        
        response.raise_for_status()

        #print (response)
        data_resp = response.json()
        #print (json.dumps (data_resp, indent=2))
        data_resp['items'][0]['contentDetails']['relatedPlaylists']['uploads']
        channel_item1 = data_resp['items'][0]
        channel_playlist_id = channel_item1['contentDetails']['relatedPlaylists']['uploads']
        return channel_playlist_id
    except requests.exceptions.RequestException as e:
        print (f"Request Exception: {e} for channel {channel_handle}")
        return None

if __name__ == "__main__":
    print ("running directly from video_stats.py")
    channel_playlist_id = get_playlist_id(CHANNEL_HANDLE)
    print (f"Channel Playlist ID: {channel_playlist_id}")
else:
    print ("running from another module")



