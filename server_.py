from flask import Flask, session, request, json
from Database import Database

app = Flask("Password manager server")
db = Database()


@app.route("/api/append", methods=["POST"])
def append():
    # The function uses the DataBase class to put new data to the database if user sends a new form
    content = request.json
    website = content["website"]
    email = content["email"]
    password = content["password"]
    db.append(website, email, password)
    return "+"


@app.route("/api/search", methods=["GET"])
def search():
    # THe function uses Database class to find email and password in the database based on the website name
    name = request.args.get("website")
    r = db.search(name)
    return json.dumps(r)


app.run(port=1337, host="0.0.0.0", debug=True)
