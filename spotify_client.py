import requests
import json
from configuration import read_credentials
import logging


class SpotifyClient:
    def __init__(self):
        self._client_id, self._client_secret = read_credentials()

    def retrieve_playlist(self, playlist_id):
        logging.info("Initiating playlist dictionary compilation.")
        self._obtain_access_token()

        playlist_name = self._obtain_playlist_name(playlist_id)
        track_list = self._obtain_tracklist(playlist_id)

        final_data = {
            "id": playlist_id,
            "name": playlist_name,
            "tracks": track_list,
        }
        return final_data

    def _obtain_access_token(self):
        logging.info("Obtaining access token.")

        token_url = "https://accounts.spotify.com/api/token"
        headers = {"Content-Type": "application/x-www-form-urlencoded"}
        payload = f"grant_type=client_credentials&client_id={self._client_id}&client_secret={self._client_secret}"

        response = requests.post(token_url, headers=headers, data=payload)
        content = json.loads(response.text)
        self._access_token = content["access_token"]

    def _obtain_playlist_name(self, playlist_id):
        logging.info("Obtaining playlist name.")
        headers = {"Authorization": f"Bearer {self._access_token}"}
        params = {"fields": "name"}

        response = requests.get(
            f"https://api.spotify.com/v1/playlists/{playlist_id}",
            headers=headers,
            params=params,
        )
        content_json = json.loads(response.text)
        return content_json["name"]

    def _obtain_tracklist(self, playlist_id):
        logging.info("Obtaining list of tracks.")
        limit = 50
        offset = 0

        track_list = []
        headers = {"Authorization": f"Bearer {self._access_token}"}
        while True:
            params = {
                "limit": limit,
                "offset": offset,
                "fields": "total, items(track(id, name, artists(name, id), album(release_date)))",
            }
            response = requests.get(
                f"https://api.spotify.com/v1/playlists/{playlist_id}/tracks",
                headers=headers,
                params=params,
            )
            content_json = json.loads(response.text)
            for item in content_json["items"]:
                song_name = item["track"]["name"]
                artists = [
                    (artist["id"], artist["name"])
                    for artist in item["track"]["artists"]
                ]
                release_date = item["track"]["album"]["release_date"]
                id = item["track"]["id"]

                track_list.append(
                    {
                        "id": id,
                        "name": song_name,
                        "artists": artists,
                        "release_date": release_date,
                    }
                )

            if content_json["total"] < offset:
                break
            offset += limit

        return track_list


if __name__ == "__main__":
    client = SpotifyClient()
    client._obtain_access_token()
    playlist_name = client._obtain_playlist_name("70SXAuhRbYIDmWHLrjM6gu")
    print(playlist_name)
    # print(json.dumps(client.retrieve_playlist("70SXAuhRbYIDmWHLrjM6gu"), indent=2))
    # logging.debug("Retrieved Spotify Playlist:")
    # logging.debug(client.retrieve_playlist("70SXAuhRbYIDmWHLrjM6gu"))
