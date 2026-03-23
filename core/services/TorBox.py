import os
from dotenv import load_dotenv
import httpx


class TorBox():
    def __init__(self) -> None:
        try:
            load_dotenv()
            if os.getenv('TORBOX_ACCESS_TOKEN') != None:
                self.torbox_access_token = os.getenv("TORBOX_ACCESS_TOKEN")
                self.headers = {
                        "Authorization": f"Bearer {self.torbox_access_token}"
                        }
            else:
                raise Exception("TORBOX ACCESS TOKEN NOT AVAILABLE")
        except Exception as e:
            print(e)

    def Search(self, TMDB_ID: str):
        url = f"https://search-api.torbox.app/torrents/tmdb:{TMDB_ID}"
        params = {
                "check_cached": "true"
                }
        return self.GetRequest(url, params)

    def CreateTorrent(self, torrentMagnet : str) -> dict:
        url = "https://api.torbox.app/v1/api/torrents/createtorrent"
        data = {
                "magnet": torrentMagnet,
                "allow_zip": False,
                "add_only_if_cached": False,
                }
        return self.PostRequest(url, data)

    def RequestDownload(self, torrentid : str):
        url = "https://api.torbox.app/v1/api/torrents/requestdl"
        params = {
                "token": self.torbox_access_token,
                "torrent_id": torrentid,
                "file_id": 0,
                "zip_link": False
                }
        return (self.GetRequest(url, params))

    def GetRequest(self, url, params) -> dict:
        try:
            with httpx.Client() as client:
                r = client.get(url, headers=self.headers, params=params)
                return r.json()

        except Exception as e: 
            print(e)
            raise

    def PostRequest(self, url, data) -> dict:
        try:
            with httpx.Client() as client:
                r = client.post(url, headers=self.headers, data=data)
                return r.json()
        except Exception as e:
            print(e)
            raise

