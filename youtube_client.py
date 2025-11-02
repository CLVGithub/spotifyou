from yt_dlp import YoutubeDL
import os
import configuration


class YoutubeClient:
    def __init__(self):
        self._listeners = []
        self.ydl_opts = {
            "format": "bestaudio/best",  # best audio stream
            # "outtmpl": self.output_template,  # output filename template
            "postprocessors": [
                {
                    "key": "FFmpegExtractAudio",  # extract audio
                    "preferredcodec": "mp3",  # convert to mp3
                    "preferredquality": "0",  # highest quality
                }
            ],
            "noplaylist": True,  # just the top result
            "quiet": True,
        }

    def _download_track(self, track_name, artists):
        artists_string = " ".join(artists)
        search_term = f"{track_name} {artists_string}"
        with YoutubeDL(self.ydl_opts) as ydl:
            info = ydl.extract_info(f"ytsearch:{search_term}", download=True)
            file_path = ydl.prepare_filename(info)
            # print("THIS IS THE FILE DOWNLOAD PATH")
            # print(file_path)
            return file_path

    def register_download_listener(self, listener):
        self._listeners.append(listener)

    def _notify_download_complete(self, track_id, file_path):
        for callback in self._listeners:
            callback(track_id, file_path)

    def download_list(self, download_list, playlist_name):
        self.ydl_opts["outtmpl"] = os.path.join(configuration.read_configurations()["download_folder"], playlist_name, "%(title)s.%(ext)s")
        for key in download_list:
            try:
                file_path = self._download_track(
                    download_list[key][0], download_list[key][1]
                )
                if file_path:
                    self._notify_download_complete(key, file_path)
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
