import configuration
import streamlit as st


class Controller:
    def __init__(self, spotify, db, youtube, view):
        self.spotify = spotify
        self.db = db
        self.youtube = youtube
        self.view = view

        # register listener
        self.youtube.register_download_listener(self._on_download_complete)

    def update_playlist(self, playlist_id):
        retrieved_playlist = self.spotify.retrieve_playlist(playlist_id)
        self.db.insert_playlist(retrieved_playlist)
        playlist_name = self.db.retrieve_playlist_name(playlist_id)

    def download_playlist(self, playlist_id):
        self.update_playlist(playlist_id)
        download_list = self.db.retrieve_download_list(playlist_id)
        playlist_name = self.db.retrieve_playlist_name(playlist_id)
        self.view.notify_toast(f"Downloading playlist: {playlist_name}")
        self.youtube.download_list(download_list, playlist_name)

    def download_all(self):
        playlists = self.db.retrieve_playlists()
        for playlist in playlists:
            playlist_id = playlist[0]
            self.download_playlist(playlist_id)

    def _on_download_complete(self, track_id, file_path):
        self.db.set_as_downloaded(track_id, file_path)

    def update_configuration(self, client_id, client_secret, download_folder):
        data = {
            "client_id": client_id,
            "client_secret": client_secret,
            "download_folder": download_folder,
        }
        configuration.write_data(data)

    def run(self):
        config = configuration.read_configurations()
        playlists = self.db.retrieve_playlists()

        actions = self.view.get_user_actions()
        print(actions)

        playlist_id = actions["add_playlist"]
        if playlist_id:
            st.session_state.add_playlist = None
            self.update_playlist(playlist_id)

        download = actions["download"]
        if download:
            playlist_id = actions["chosen_playlist_id"]
            if playlist_id:
                self.download_playlist(playlist_id)
            # st.session_state.chosen_playlist_id = None
            st.session_state.download = False

        action = actions["update_configuration"]
        if action:
            st.session_state.update_configuration = None
            self.update_configuration(
                action["client_id"],
                action["client_secret"],
                action["download_folder"],
            )

        action = actions["download_all"]
        if action:
            st.session_state.download_all = None
            self.download_all()

        self.view.render(config, playlists)
