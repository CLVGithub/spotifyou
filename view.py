import streamlit as st


class View:
    def get_user_actions(self):
        return {
            "update_configuration": st.session_state.get("update_configuration", None),
            "add_playlist": st.session_state.get("add_playlist", None),
        }

    def render(self, config):
        st.header("Spotify Playlist Downloader")
        tabs = st.tabs(["Download", "Browse", "Settings"])

        with tabs[0]:
            st.subheader("Add Playlist")
            st.write("Enter a playlist's ID to add it to the database.")
            playlist_id = st.text_input("Playlist ID")
            if st.button("Add Playlist"):
                st.session_state.add_playlist = playlist_id

            st.subheader("Download Playlist")
            st.write("Select a playlist to download from the dropdown menu.")
            choice = st.selectbox("Playlists", ["beatles", "mampo playlist"])
            print(choice)

        with tabs[2]:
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
                st.toast("Settings updated!", icon="❤️")
