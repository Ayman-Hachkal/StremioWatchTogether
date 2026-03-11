import json
from SearchTMDB import SearchTMDB
from searchTorBox import searchTorBox


def TestSearchTMDBMovie():
    search = SearchTMDB()
    SearchMovie : dict | None= search.SearchMovie("Avengers", 1) 
    if type(SearchMovie) == dict:
        movie_id = SearchMovie["results"][0]["id"]
        return movie_id
    else:
        return None

def TestSearchTorBox(TMDB_ID):
    search = searchTorBox()
    return search.Search(TMDB_ID)

id = TestSearchTMDBMovie()
if id != None: 
    torbox_list : dict | None = TestSearchTorBox(TMDB_ID=id) 
    if torbox_list != None:
        data = torbox_list["data"]
        print(torbox_list["data"].keys())



