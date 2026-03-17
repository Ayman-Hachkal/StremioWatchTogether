from fastapi import FastAPI

import SearchTMDB
from TorBox import TorBox

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/search/{movie_name}")
async def get_movie(movie_name: str):
    tmdb = SearchTMDB.SearchTMDB()
    return tmdb.SearchMovie(movie_name, 1)

@app.get("/search/tv/{tv_name}")
async def get_tv(tv_name: str):
    tmdb = SearchTMDB.SearchTMDB()
    return tmdb.SearchTV(tv_name, 1)

@app.get("/torbox/gettorrents/{tmdb_id}")
async def Search(tmdb_id: str):
    tb = TorBox()
    response = tb.Search(tmdb_id)
    return response

@app.get("/torbox/createtorrent/{magnet}")
async def create_torrent(magnet: str):
    tb = TorBox()
    response = tb.CreateTorrent(magnet)
    return response 

@app.get("/torbox/requestDownload/{torrentid}")
async def request_download(torrent: str):
    tb = TorBox()
    response = tb.RequestDownload(torrent)
    return response 
