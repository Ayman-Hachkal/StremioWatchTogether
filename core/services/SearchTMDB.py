import json
import os
import httpx
from dotenv import load_dotenv

class SearchTMDB:
    def __init__(self):
        load_dotenv()
        self.API_KEY = os.getenv('TMDB_API_KEY')

    def SearchMovie(self, search_name, page_num) -> dict | None:
        url = f"https://api.themoviedb.org/3/search/movie?api_key={self.API_KEY}&language=en-US&query={search_name}&page={page_num}&include_adult=false"
        json : dict | None = self.get_request(url)
        return json

    def SearchTV(self, search_name, page_num):
        url = f"https://api.themoviedb.org/3/search/tv?api_key={self.API_KEY}&language=en-US&query={search_name}&page={page_num}&include_adult=false"
        json = self.get_request(url)
        return json

    #Get Request 
    def get_request(self, url) -> dict | None: 
        try: 
            with httpx.Client() as client:
                r = client.get(url)
                return r.json()
        except Exception as e:
            print(e)

    def search_episode(self, imdb_id):
        url = f"https://api.themoviedb.org/3/tv/{imdb_id}?api_key={self.API_KEY}&language=en-US"
        json = self.get_request(url)
        return json

        





