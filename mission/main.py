import flask
import database

app = flask.Flask("server")

@app.route("/")
def home_page():
    images = database.get_images()
    result = ""
    for name, url in images:
        result+=f"<h1>{name}</h1> <img src = {url} /> \n"
    return result

app.run()