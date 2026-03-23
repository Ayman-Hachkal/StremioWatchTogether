from typing import Annotated
from fastapi import Depends, FastAPI

from core.services import SearchTMDB, TorBox
from core import auth

app = FastAPI()

app.include_router(auth.router)

@app.get("/search/{movie_name}")
async def get_movie(movie_name: str):
    tmdb = SearchTMDB.SearchTMDB()
    return tmdb.SearchMovie(movie_name, 1)

@app.get("/search/tv/{tv_name}")
async def get_tv(tv_name: str):
    tmdb = SearchTMDB.SearchTMDB()
    return tmdb.SearchTV(tv_name, 1)

@app.get("/torbox/gettorrents/{tmdb_id}")
async def Search(token: auth.common_auth, tmdb_id: str):
    tb = TorBox.TorBox()
    response = tb.Search(tmdb_id)
    return response

@app.get("/torbox/createtorrent/{magnet}")
async def create_torrent(token: auth.common_auth, magnet: str):
    tb = TorBox.TorBox()
    response = tb.CreateTorrent(magnet)
    return response 

@app.get("/torbox/requestDownload/{torrentid}")
async def request_download(token: auth.common_auth, torrent: str):
    tb = TorBox.TorBox()
    response = tb.RequestDownload(torrent)
    return response 
