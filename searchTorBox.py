import os
from dotenv import load_dotenv
import httpx


class searchTorBox():
    def __init__(self) -> None:
        try:
            load_dotenv()
            if os.getenv('TORBOX_ACCESS_TOKEN') != None:
                self.torbox_access_token = os.getenv("TORBOX_ACCESS_TOKEN")
            else:
                raise Exception("TORBOX ACCESS TOKEN NOT AVAILABLE")
        except Exception as e:
            print(e)

    def Search(self, TMDB_ID: str):
        url = f"https://search-api.torbox.app/torrents/tmdb:{TMDB_ID}"
        headers = {
                "Authorization": f"Bearer {self.torbox_access_token}"
                }
        params = {
                "check_cached": "true"
                }
        try:
            with httpx.Client() as client:
                r = client.get(url, headers=headers, params=params)
                return r.json()

        except Exception as e: 
            print(e)
