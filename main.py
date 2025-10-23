from spotify_client import SpotifyClient
from db_manager import DatabaseManager
from youtube_client import YoutubeClient
from controller import Controller
import sys
import logging

PLAYLIST_ID = "70SXAuhRbYIDmWHLrjM6gu"


def main():
    spotify = SpotifyClient()
    db = DatabaseManager()
    youtube = YoutubeClient()
    controller = Controller(spotify, db, youtube)

    # controller.update_playlist(sys.argv[1])

    controller.download_playlist(sys.argv[1])
    # playlist = client.retrieve_playlist(PLAYLIST_ID)
    # print(playlist)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    main()
