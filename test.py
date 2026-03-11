import json
from SearchTMDB import SearchTMDB
from searchTorBox import searchTorBox


def TestSearchTMDBMovie():
    search = SearchTMDB()
    SearchMovie = search.SearchMovie("Avengers", 1)
    print(json.dumps(SearchMovie, indent=1))

def TestSearchTorBox(TMDB_ID):
    search = searchTorBox()
    search.Search(TMDB_ID)


TestSearchTMDBMovie()



