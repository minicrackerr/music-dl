import os
import deezer
from func.downloader import Downloader
from func.fetcher import Fetcher
from func.embedder import Embedder
from func.config import print_log, OUTPUT_FOLDER,illegal_characters

class Initiation():

    @staticmethod
    def initiate_download(track: deezer.Track) -> dict[bool, deezer.Track]:
        """
        Takes a deezer.Track object and downloads the track.
        Returns:
            {"state": bool, 
             "track": deezer.Track}
        """

        #assemble file path and check for illegal characters
        file_path = f"{OUTPUT_FOLDER}/{illegal_characters(track.artist.name)}/{illegal_characters(track.artist.name)} - {illegal_characters(track.album.title)}/"
        file_name = f"{illegal_characters(track.album.artist.name)} - {illegal_characters(track.title)}.mp3"
        track_path = [file_path, file_name]
        
        #check for existence
        if os.path.exists(file_path+file_name):
            print_log("Song already downloaded", f"{track.artist.name} - {track.album.title} - {track.title}")
            return {"state": True, "track": track}

        #search on youtube
        yt_result = Fetcher.fetch_song(track=track)
        
        if yt_result["state"]:
            print_log("Track found", f'{track.artist.name} - {track.title} - https://www.youtube.com/watch?v={yt_result["track_id"]}')
        else:
            print_log("Track not found", f'{track.artist.name} - {track.title}')
            return {"state": False, "track": track}

        #download from youtube
        download_result = Downloader.download_song(track=track, song_id=yt_result["track_id"], track_path=track_path)
        
        if download_result["state"]: 
            print_log("Downloaded", f'{track.artist.name} - {track.title}')
        else:
            print_log("Download failed", f'{track.artist.name} - {track.title}')
            return {"state": False, "track": track}

        #embedding metadata from deezer
        Embedder(track=track, track_path=track_path).embed_all()
        return {"state": True, "track": track}