import flask

app = flask.Flask(__name__)

@app.route("/hello/<name>")
def home(name):
    return flask.render_template("index.html", name=name)


app.run()