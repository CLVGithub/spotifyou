from spotify_client import SpotifyClient

CLIENT_ID = "4e3d603e77004193916599000362d624"
CLIENT_SECRET = "49ddfa67853a4efa9f824152f1b102f7"
PLAYLIST_ID = "70SXAuhRbYIDmWHLrjM6gu"


def main():
    client = SpotifyClient(CLIENT_ID, CLIENT_SECRET)
    client.download_playlist(PLAYLIST_ID)


if __name__ == "__main__":
    main()
