from flask import Flask, render_template, request    # this will install the flask framework

app = Flask(__name__)   # object creation of app and __name__ tells the location of the app

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/About")
def about():
    return render_template("about.html")

@app.route("/Contact", methods=["GET","POST"])
def contact():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        contact = request.form["mobilenumber"]
        message = request.form["message"]
        print(name,'\n', email,'\n', contact,'\n', message)
        
    return render_template("contact.html")

@app.route("/Projects")
def projects():
    return render_template("projects.html")

if __name__ == "__main__":        # Ensures that server runs only when the file runs
    app.run(debug=True)