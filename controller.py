import configuration


class Controller:
    def __init__(self, spotify, db, youtube):
        self.spotify = spotify
        self.db = db
        self.youtube = youtube

        # register listener
        self.youtube.register_download_listener(self._on_download_complete)

    def _update_playlist(self, playlist_id):
        retrieved_playlist = self.spotify.retrieve_playlist(playlist_id)
        self.db.insert_playlist(retrieved_playlist)

    def download_playlist(self, playlist_id):
        self._update_playlist(playlist_id)
        download_list = self.db.retrieve_download_list(playlist_id)
        self.youtube.download_list(download_list)

    # FIX: Have it also send the download location with the file name to be inserted into the db
    def _on_download_complete(self, track_id, file_path):
        self.db.set_as_downloaded(track_id, file_path)

    def update_configuration(self, client_id, client_secret, download_folder):
        data = {
            "client_id": client_id,
            "client_secret": client_secret,
            "download_folder": download_folder,
        }
        configuration.write_data(data)

    # def run(self):
