from typing import Any
import deezer
from func.search import Search
from func.initiation import Initiation
from config import print_log, OUTPUT_FOLDER,illegal_characters

def failiure_list(dl_result):        
    failiure_list: dict[deezer.Track] = {}
    if not dl_result["state"]:
        failiure_list[f"{dl_result['track'].artist.name} - {dl_result['track'].title}"] = dl_result['track']
    #write to file
    print(failiure_list)

while True:
    print("---------------------------------------------------------------")
    while True:
        try: 
            modus = int(input("Quit (0) | Song (1) | Album (2) | Artist (3) | "))
            if modus in range(0,4): break
        except ValueError: pass
    if modus == 0: break

    while True:
        userInput = input("What do you want to search for | ")
        if not userInput == "": break
    print("---------------------------------------------------------------")

    search = Search(modus=modus, request=userInput)
    deezer_result = search.choice(result=search.search())
    
    dl_result: dict[bool, deezer.Track]    
    match modus:
        case 1:
            failiure_list(Initiation.initiate_download(track=deezer_result))
        case 2:
            for track in deezer_result.tracks:
                failiure_list(Initiation.initiate_download(track=track))
        case 3:
            for album in deezer_result.get_albums():
                for track in album.tracks:
                    failiure_list(Initiation.initiate_download(track=track))