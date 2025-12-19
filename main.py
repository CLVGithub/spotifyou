from spotify_client import SpotifyClient
from db_manager import DatabaseManager
from youtube_client import YoutubeClient
from controller import Controller
from view import View
import logging


def main():
    # FIX: requires pressing Add/Update Playlist twice to add playlist to database
    spotify = SpotifyClient()
    db = DatabaseManager()
    youtube = YoutubeClient()
    view = View()
    controller = Controller(spotify, db, youtube, view)

    controller.run()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    main()
