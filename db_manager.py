import psycopg
import re
import json


class DatabaseManager:
    def __init__(self):
        self.conn = psycopg.connect(
            host="localhost",
            dbname="spotifyou",
            user="postgres",
            password="1234",
            port=5432,
        )
        self.conn.autocommit = True

    def _close(self):
        self.conn.close()

    def _drop_all_tables(self):
        with self.conn.cursor() as cur:
            query = """
                DROP TABLE IF EXISTS playlist_tracks;
            """
            cur.execute(query)
            query = """
                DROP TABLE IF EXISTS track_artists;
            """
            cur.execute(query)
            query = """
                DROP TABLE IF EXISTS tracks;
            """
            cur.execute(query)
            query = """
                DROP TABLE IF EXISTS artists;
            """
            cur.execute(query)
            query = """
                DROP TABLE IF EXISTS playlists;
            """
            cur.execute(query)

    def _setup_tables(self):
        with self.conn.cursor() as cur:
            query = """
                CREATE TABLE IF NOT EXISTS tracks (
                    id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    year INT,
                    downloaded BOOLEAN DEFAULT FALSE,
                    file_path TEXT
                );
            """
            cur.execute(query)

            query = """
                CREATE TABLE IF NOT EXISTS artists (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL
            );
            """
            cur.execute(query)

            query = """
                CREATE TABLE IF NOT EXISTS track_artists (
                track_id TEXT NOT NULL,
                artist_id TEXT NOT NULL,
                PRIMARY KEY (track_id, artist_id),
                FOREIGN KEY (track_id) REFERENCES tracks(id) ON DELETE CASCADE,
                FOREIGN KEY (artist_id) REFERENCES artists(id) ON DELETE CASCADE
            );
            """
            cur.execute(query)

            query = """
                CREATE TABLE IF NOT EXISTS playlists (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL
            );
            """
            cur.execute(query)

            query = """
                CREATE TABLE IF NOT EXISTS playlist_tracks (
                playlist_id TEXT NOT NULL,
                track_id TEXT NOT NULL,
                PRIMARY KEY (playlist_id, track_id),
                FOREIGN KEY (playlist_id) REFERENCES playlists(id) ON DELETE CASCADE,
                FOREIGN KEY (track_id) REFERENCES tracks(id) ON DELETE CASCADE
            );
            """
            cur.execute(query)

    def insert_playlist(self, playlist):
        playlist_id = playlist["id"]
        playlist_name = playlist["name"]
        tracks = playlist["tracks"]

        with self.conn.cursor() as cur:
            query = """
                INSERT INTO playlists (id, name)
                VALUES (%s, %s)
                ON CONFLICT (id) DO NOTHING;
            """
            params = (playlist_id, playlist_name)
            cur.execute(query, params)

            for track in tracks:
                year = re.findall(r"(\d{4})", track["release_date"])[0]
                track_id = track["id"]
                track_name = track["name"]
                artists = track["artists"]

                query = """
                    INSERT INTO tracks (id, name, year)
                    VALUES (%s, %s, %s)
                    ON CONFLICT (id) DO NOTHING;
                """
                params = (
                    track_id,
                    track_name,
                    year,
                )
                cur.execute(query, params)

                query = """
                    INSERT INTO playlist_tracks (playlist_id, track_id)
                    VALUES (%s, %s)
                    ON CONFLICT (playlist_id, track_id) DO NOTHING;
                """
                params = (playlist_id, track_id)
                cur.execute(query, params)

                for artist in artists:
                    artist_id = artist[0]
                    query = """
                        INSERT INTO artists (id, name)
                        VALUES (%s, %s)
                        ON CONFLICT (id) DO NOTHING;
                    """
                    params = (artist_id, artist[1])  # id and name
                    cur.execute(query, params)

                    query = """
                        INSERT INTO track_artists (track_id, artist_id)
                        VALUES (%s, %s)
                        ON CONFLICT (track_id, artist_id) DO NOTHING;
                    """
                    params = (track_id, artist_id)
                    cur.execute(query, params)

    def retrieve_download_prompts(self, playlist_id):
        with self.conn.cursor() as cur:
            query = """
                SELECT t.id, t.name, a.name
                FROM tracks t
                JOIN track_artists ta on t.id = ta.track_id
                JOIN artists a on ta.artist_id = a.id
                WHERE downloaded = false
            """
            cur.execute(query)

            data = cur.fetchall()
            track_dict = {}
            for track in data:
                track_dict[track[0]] = (
                    f"{track[1]} {track[2]}"
                    if track[0] not in track_dict
                    else f"{track_dict[track[0]]} {track[2]}"
                )

            return track_dict


if __name__ == "__main__":
    # wipe all the tables
    # db = DatabaseManager()
    # db._drop_all_tables()
    # db = DatabaseManager()
    # db._setup_tables()
    # db._close()

    db = DatabaseManager()
    tracks = db.retrieve_download_prompts("70SXAuhRbYIDmWHLrjM6gu")
    print(json.dumps(tracks, indent=2))
    print(len(tracks))
