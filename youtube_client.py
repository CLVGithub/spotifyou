from yt_dlp import YoutubeDL
import os


class YoutubeClient:
    def __init__(self, download_folder):
        self._listeners = []
        self.output_template = os.path.join(download_folder, "%(title)s.%(ext)s")
        self.ydl_opts = {
            "format": "bestaudio/best",  # best audio stream
            "outtmpl": self.output_template,  # output filename template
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
            print(info)
            # error_code = ydl.download([f"ytsearch:{search_term}"])  # -show -live
            # if error_code == 0:
            #     return True
            # return False

    def register_download_listener(self, listener):
        self._listeners.append(listener)

    def _notify_download_complete(self, track_id, file_path):
        for callback in self._listeners:
            callback(track_id, file_path)

    def download_list(self, download_list, download_path):
        for key in download_list:
            try:
                success = self._download_track(
                    download_list[key][0], download_list[key][1]
                )
                if success:
                    self._notify_download_complete(key, "NEED FILEPATH IMPLEMENTATION")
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
