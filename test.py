from SearchTMDB import SearchTMDB
from TorBox import TorBox 

def TestSearchTMDBMovie():
    search = SearchTMDB()
    SearchMovie : dict | None= search.SearchMovie("Avengers", 1) 
    if type(SearchMovie) == dict:
        movie_id = SearchMovie["results"][0]["id"]
        return movie_id
    else:
        return None

def TestSearchTorBox(TMDB_ID):
    search = TorBox()
    return search.Search(TMDB_ID)


tb = TorBox()
id = TestSearchTMDBMovie()
if id != None: 
    torbox_list : dict | None = TestSearchTorBox(TMDB_ID=id) 
    if torbox_list != None:
        data = torbox_list["data"]
        magnet = data["torrents"][0]["magnet"]
        torrent : dict = tb.CreateTorrent(torrentMagnet=magnet)
        tb.RequestDownload(torrentid=torrent["data"]["torrent_id"])




