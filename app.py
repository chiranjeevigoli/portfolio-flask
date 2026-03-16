from flask import Flask, render_template        # this will install the flask framework

app = Flask(__name__)   # object creation of app and __name__ tells the location of the app

@app.route("/")

def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/projects")
def projects():
    return render_template("projects.html")

if __name__ == "__main__":        # Ensures that server runs only when the file runs
    app.run(debug=True)