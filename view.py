import streamlit as st


class View:
    def update_configuration(client_id, client_secret, download_folder):
        pass

    def register_config_listener():
        pass

    def sync_playlists():
        print("syncing playlists...")

    def render(self):
        st.header("Spotify Playlist Downloader")
        tabs = st.tabs(["Download", "Browse", "Settings"])

        with tabs[0]:
            st.subheader("Add Playlist")
            st.write("Enter a playlist's ID to add it to the database.")
            playlist_id = st.text_input("Playlist ID")
            if st.button("Add Playlist"):
                st.toast("The button was pressed!", icon="😍")

            st.subheader("Download Playlist")
            st.write("Select a playlist to download from the dropdown menu.")
            choice = st.selectbox("Playlists", ["beatles", "mampo playlist"])
            print(choice)

        with tabs[2]:
            client_id = st.text_input("Client ID")
            client_secret = st.text_input("Client Secret")
            download_folder = st.text_input("Download Folder")
            if st.button(
                "Apply Settings",
                on_click=self.update_configuration,
                args=(client_id, client_secret, download_folder),
            ):
                st.toast("The button was pressed!", icon="😍")
