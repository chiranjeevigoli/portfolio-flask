from flask import Flask, render_template, request    # this will install the flask framework, render_template function, request
import mysql.connector



app = Flask(__name__)   # object creation of app and __name__ tells the location of the app

'''db = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Root@1346",
    database = "Portfolio"
)'''

#cursor = db.cursor()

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
        contact = int(request.form["mobilenumber"])
        message = request.form["message"]
        
        #sql = "INSERT INTO info(user_name, email, contact_number, message) VALUES (%s, %s, %s, %s)" 
        #values = (name, email, contact, message)
        #cursor.execute(sql, values)
        #db.commit()
        print(f"Your name:{name} \n Your email: {email} \n Your contact: {contact} \n Your message: {message}")
        
    return render_template("contact.html")

@app.route("/Projects")
def projects():
    #cursor.execute("SELECT * FROM projects")
    #all_projects = cursor.fetchall()  # fetches all rows from table projects
    #return render_template("projects.html", projects=all_projects)
    pass
if __name__ == "__main__":         # Ensures that server runs only when the file runs
    #app.run(debug=True)
    app.run(host="0.0.0.0", port = 10000)