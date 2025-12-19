import streamlit as st


class View:
    def get_user_actions(self):
        return {
            "update_configuration": st.session_state.get("update_configuration", None),
            "add_playlist": st.session_state.get("add_playlist", None),
            "chosen_playlist_id": st.session_state.get("chosen_playlist_id", None),
            "download": st.session_state.get("download", False),
            "download_all": st.session_state.get("download_all", False),
        }

    def _set_download_state(self, playlist_id):
        st.session_state.download = True
        st.session_state.chosen_playlist_id = playlist_id

    def _set_download_all_state(self):
        st.session_state.download_all = True

    def notify_toast(self, notification):
        st.toast(notification)

    def render(self, config, playlists):
        st.header("Spotify Playlist Downloader")
        tabs = st.tabs(["Download", "Settings"])

        with tabs[0]:
            st.subheader("Add Playlist")
            st.write(
                "Enter a playlist's ID to add it to the database.  It can then be downloaded."
            )
            playlist_id = st.text_input("Playlist ID")
            if st.button("Add/Update Playlist"):
                st.session_state.add_playlist = playlist_id

            st.subheader("Download Playlist")
            st.write("Select a playlist to download from the dropdown menu.")
            playlist_ids = [x for x, _ in playlists]
            playlist_names = [y for _, y in playlists]
            name_to_id = dict(zip(playlist_names, playlist_ids))
            choice = st.selectbox("Playlists", playlist_names)

            chosen_playlist_id = name_to_id[choice] if choice else None
            # if choice:
            #     chosen_playlist_id = name_to_id[choice]
            # else:
            #     chosen_playlist_id = None

            st.button(
                "Download",
                on_click=self._set_download_state,
                args=(chosen_playlist_id,),
            )
            st.button("Download All", on_click=self._set_download_all_state)

        with tabs[1]:
            client_id = st.text_input("Client ID", placeholder=config["client_id"])
            client_secret = st.text_input(
                "Client Secret", placeholder=config["client_secret"]
            )
            download_folder = st.text_input(
                "Download Folder", placeholder=config["download_folder"]
            )
            if st.button("Apply Settings"):
                st.session_state.update_configuration = {
                    "client_id": client_id,
                    "client_secret": client_secret,
                    "download_folder": download_folder,
                }
                st.toast("Settings updated!", icon="🎉")
