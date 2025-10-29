from spotify_client import SpotifyClient
from db_manager import DatabaseManager
from youtube_client import YoutubeClient
from controller import Controller
from view import View
import sys
import logging

PLAYLIST_ID = "70SXAuhRbYIDmWHLrjM6gu"


def main():
    spotify = SpotifyClient()
    db = DatabaseManager()
    youtube = YoutubeClient("/home/conraad/")
    view = View()
    controller = Controller(spotify, db, youtube, view)

    controller.run()

    # controller.download_playlist(sys.argv[1])


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    main()
