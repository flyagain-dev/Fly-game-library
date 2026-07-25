from app import app
from flask import render_template

games = ["Cyberpunk", "Skyrim", "GTA"]

print(games[0])

@app.route("/")
def index():
	return render_template("index.html")

@app.route("/games")
def games_page():
	return render_template("games.html", games=games)