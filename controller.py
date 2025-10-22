class Controller:
    def __init__(self, spotify, db, youtube):
        self.spotify = spotify
        self.db = db
        self.youtube = youtube

    def update_playlist(self, playlist):
        retrieved_playlist = self.spotify.retrieve_playlist(playlist)
        self.db.insert_playlist(retrieved_playlist)
