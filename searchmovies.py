import os
import httpx
from dotenv import load_dotenv

class searchMovies:
    def __init__(self):
        self.API_KEY = os.getenv('API_KEY')

    def search(self, search_name, page_num):
        url = f"https://api.themoviedb.org/3/search/movie?api_key={self.API_KEY}&language=en-US&query={search_name}&page={page_num}&include_adult=false"
        json = self.get_request(url)
        return json

    def search_tv(self, search_name, page_num):
        url = f"https://api.themoviedb.org/3/search/tv?api_key={self.API_KEY}&language=en-US&query={search_name}&page={page_num}&include_adult=false"
        json = self.get_request(url)
        return json

    #Get Request 
    def get_request(self, url):
        get_request = httpx.get(url)
        return get_request.json()

    def search_episode(self, imdb_id):
        url = f"https://api.themoviedb.org/3/tv/{imdb_id}?api_key={self.API_KEY}&language=en-US"
        json = self.get_request(url)
        return json

        





