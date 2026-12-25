from deezer.resources.track import Track
import flask
import deezer
from func.initiation import Initiation
from func.config import Json_Interactions

app = flask.Flask(__name__)
client = deezer.Client()


class App:
    def __init__(self):
        self.search_result = None

    @app.route("/<liedwunsch>")
    def home(liedwunsch):
        if not liedwunsch == "favicon.ico":
            print(liedwunsch)
            search_result = client.search(liedwunsch)
            return flask.render_template("index.html", result=search_result)
        else:
            return "Gib einen Song in die suchleiste ein"

    @app.route("/download", methods=["GET"])
    def searchbar():
        search_result = client.search(str(flask.request.args.get("searchbar")))
        return flask.render_template("index.html", result=search_result)

    @app.route("/download/<track_id>", methods=["GET"])
    def download(track_id):
        if not Json_Interactions.lock(): return "a download is already in process"

        track: deezer.Track = client.get_track(track_id)
        status: dict[bool, Track] = Initiation.initiate_download(track=track)
        Json_Interactions.lock(task="unlock")

        if status["state"]: return "download complete" 
        else: return "download failed"
        

app.run(debug=True)