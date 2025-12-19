import psycopg
import re
import json


# TODO: create a spotifyou database if it doesn't already exist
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
        self._setup_tables()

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

    def retrieve_download_list(self, playlist_id):
        with self.conn.cursor() as cur:
            query = """
                SELECT t.id, t.name, a.name
                FROM tracks t
                JOIN track_artists ta on t.id = ta.track_id
                JOIN artists a on ta.artist_id = a.id
                JOIN playlist_tracks pa on pa.track_id = t.id
                WHERE downloaded = false and pa.playlist_id = %s
            """
            params = (playlist_id,)
            cur.execute(query, params)

            data = cur.fetchall()

            track_dict = {}
            for track_id, track_name, artist_name in data:
                if track_id not in track_dict:
                    track_dict[track_id] = [track_name, [artist_name]]
                else:
                    track_dict[track_id][1].append(artist_name)

            return track_dict

    def set_as_downloaded(self, track_id, file_path):
        with self.conn.cursor() as cur:
            query = """
                update tracks
                set downloaded = true,
                file_path = %s
                where id = %s;
            """
            params = (file_path, track_id)
            cur.execute(query, params)

    def retrieve_playlists(self):
        with self.conn.cursor() as cur:
            query = """
                SELECT *
                FROM playlists
            """
            cur.execute(query)
            data = cur.fetchall()
            return data

    def retrieve_playlist_name(self, playlist_id):
        with self.conn.cursor() as cur:
            query = """
                SELECT name
                FROM playlists
                WHERE id = %s
            """
            params = (playlist_id,)
            cur.execute(query, params)
            data = cur.fetchone()
            return data[0]


if __name__ == "__main__":
    # wipe all the tables
    # db = DatabaseManager()
    # db._drop_all_tables()
    # db = DatabaseManager()
    # db._setup_tables()
    # db._close()
    #
    db = DatabaseManager()
    db.retrieve_playlist_name("0D0jSRlZhzHpZs8WxpuNrh")
    # db.retrieve_playlists()
    db._close()
