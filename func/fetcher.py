from typing_extensions import Dict
import deezer
from ytmusicapi import YTMusic

from config import print_log, OUTPUT_FOLDER

class Fetcher():
    
    @staticmethod
    def fetch_song(track: deezer.Track) -> dict:
        """
        Takes a deezer.Track object and searches it up on YouTube.
        Returns:
            {"state": bool,
             "track_id": str or None,
             "track": deezer.Track}
        """

        ytm = YTMusic()
        yt_tracks = ytm.search(query=f"{track.title} - {track.artist.name}",filter="songs")
        for yt_track in yt_tracks:
            if yt_track["title"] == track.title and yt_track["artists"][0]["name"] == track.artist.name:
                return {"state": True, "track_id": yt_track["videoId"], "track": track}
        return {"state": False, "track_id": None, "track": track}