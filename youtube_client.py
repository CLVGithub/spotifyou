from yt_dlp import YoutubeDL


class YoutubeClient:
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

    def __init__(self):
        self._listeners = []

    def _download_track(self, track_name, artists):
        artists_string = " ".join(artists)
        search_term = f"{track_name} {artists_string}"
        with YoutubeDL(self.ydl_opts) as ydl:
            error_code = ydl.download([f"ytsearch:{search_term}"])  # -show -live
            if error_code == 0:
                return True
            return False

    def add_download_listener(self, listener):
        self._listeners.append(listener)

    def _notify_download_complete(self, track_id):
        for callback in self._listeners:
            callback(track_id)

    def download_list(self, download_list):
        for key in download_list:
            try:
                success = self._download_track(
                    download_list[key][0], download_list[key][1]
                )
                if success:
                    self._notify_download_complete(key)
            except Exception as e:
                print(
                    f"Unexpected error encountered during download of track {download_list[key][0]}: {e}"
                )


if __name__ == "__main__":
    youtube = YoutubeClient()
    youtube._download_track(
        "dyIeNYt_Vvs",
        [" "],
    )
