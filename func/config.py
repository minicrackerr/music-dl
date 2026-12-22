import json

MAX_SEARCH_RESULTS = 10
OUTPUT_FOLDER = "output"

def print_log(label: str,message: str):
    print(f">>> {label} || {message}")

def illegal_characters(string: str) -> str:
    for x in ["\\","/",":","*","?",'"',"<",">","|","."]:
        string = string.replace(x,"")
    return string

class Json_Interactions():
    def load():
        with open("func/config.json", "r") as f:
            return json.load(f)

    def save(data):
        with open("func/config.json", "w") as f:
            json.dump(data,f)

    def lock(task="lock"):
        config = Json_Interactions.load()
        if task == "lock":
            if config["locked"]: return False
            config.update({"locked": True})
            Json_Interactions.save(config)
            return True
        elif task == "unlock":
            config.update({"locked": False})
            Json_Interactions.save(config)