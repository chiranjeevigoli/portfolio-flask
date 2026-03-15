from flask import Flask          # this will install the flask framework

app = Flask(__name__)   # object creation of app and __name__ tells the location of the app

@app.route("/")

def home():
    return "Welcome to My Portfolio Website"

if __name__ == "__main__":        # Ensures that server runs only when the file runs
    app.run(debug=True)