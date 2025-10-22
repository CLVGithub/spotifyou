import yt_dlp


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

    def download_track(self, track_name, artists):
        artists_string = " ".join(artists)
        search_term = f"{track_name} {artists_string}"
        with yt_dlp.YoutubeDL(self.ydl_opts) as ydl:
            ydl.download([f"ytsearch:{search_term}"])

    # def download_everything(self):
    #     content_json = json.loads(response.text)
    #     print(json.dumps(content_json, indent=2))
    #     for item in content_json["items"]:
    #         song_name = item["track"]["name"]
    #         artists = [artist["name"] for artist in item["track"]["artists"]]
    #         artists_string = " ".join(artists)
    #         search_term = f"{song_name} {artists_string}"
    #         print(search_term)
    #         print("Downloading...")
    #         with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    #             ydl.download([f"ytsearch:{search_term}"])


if __name__ == "__main__":
    youtube = YoutubeClient()
    youtube.download_track("somewhere I belong", ["linkin park"])
