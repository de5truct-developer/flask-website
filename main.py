from flask import * 
import get_db

app = Flask("server")

@app.route("/", methods = ["GET", "POST"])
def main_page():
    data = {"name": "anatoly", "age":23}
    data2 = ["apple", "banana","orange"]
    return render_template("notes.html", username = "anatoly123", person = data,products = data2)


app.run(debug=True, port = 5000, host = "0.0.0.0")
