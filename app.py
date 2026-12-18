from urllib.parse import quote

from flask import Flask, render_template, request

import ai
from songs import ARTISTS

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    liked = []
    playlist = None
    error = None

    if request.method == "POST":
        liked = request.form.getlist("liked")
        if len(liked) < 3:
            error = "Pick at least three songs."
        else:
            try:
                playlist = []
                for song, artist, reason in ai.recommend(liked):
                    # a normal spotify search link, no login needed
                    link = "https://open.spotify.com/search/" + quote(song + " " + artist)
                    playlist.append((song, artist, reason, link))
            except Exception as e:
                error = "The AI service failed: " + str(e)

    return render_template("index.html", artists=ARTISTS, liked=liked,
                           playlist=playlist, error=error)


if __name__ == "__main__":
    app.run(debug=True, port=5001)
