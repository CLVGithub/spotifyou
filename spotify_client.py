import requests
import json
import yt_dlp
from credentials import Credentials


output_template = "%(title)s.%(ext)s"

ydl_opts = {
    "format": "bestaudio/best",  # best audio stream
    "outtmpl": output_template,  # output filename template
    "postprocessors": [
        {
            "key": "FFmpegExtractAudio",  # extract audio
            "preferredcodec": "mp3",  # convert to mp3
            "preferredquality": "0",  # highest quality
        }
    ],
    "noplaylist": True,  # just the top result
}


class SpotifyClient:
    def __init__(self, client_id, client_secret):
        # TODO: static class for credential retrieval
        self._client_id = Credentials.read_credentials()
        self._client_id = client_id
        self._client_secret = client_secret

    def download_playlist(self, playlist_url):
        self._obtain_access_token()
        self._obtain_song_list(playlist_url)

    def _obtain_access_token(self):
        token_url = "https://accounts.spotify.com/api/token"
        headers = {"Content-Type": "application/x-www-form-urlencoded"}
        payload = f"grant_type=client_credentials&client_id={self._client_id}&client_secret={self._client_secret}"

        response = requests.post(token_url, headers=headers, data=payload)
        content = json.loads(response.text)
        self._access_token = content["access_token"]

    def _obtain_song_list(self, playlist_id):
        headers = {"Authorization": f"Bearer {self._access_token}"}
        params = {
            "limit": 1,
            "offset": 225,
            "fields": "total, items(track(name, artists(name)))",
        }
        response = requests.get(
            f"https://api.spotify.com/v1/playlists/{playlist_id}/tracks",
            headers=headers,
            params=params,
        )
        content_json = json.loads(response.text)
        print(json.dumps(content_json, indent=2))

        for item in content_json["items"]:
            song_name = item["track"]["name"]
            artists = [artist["name"] for artist in item["track"]["artists"]]
            artists_string = " ".join(artists)
            search_term = f"{song_name} {artists_string}"
            print(search_term)
            print("Downloading...")
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([f"ytsearch:{search_term}"])
