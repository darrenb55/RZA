import sys
import mysql.connector
from flask import Flask ,render_template , request , flash , redirect,url_for
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

config = {
    "user":"tl_S2400491",
    "password":"tl_S2400491",
    "host":"ND-COMPSCI",
    'database':"new_DB"
}

try:
    cnx = mysql.connector.connect(**config)
    cnx.close()
    print("connected!")
    print("!"*100)
except mysql.connector.Error as e:
    print("#"*len(e.msg))
    print(e.msg)
    print("#"*len(e.msg))
    print("")
    sys.exit()

app = Flask(__name__)
app.secret_key = "new_DB"
def register_routes(app,db):
    @app.route('/')
    def home_page():  # put application's code here
        return render_template("index.html")
    @app.route('/login')
    def login_page():  # put application's code here
        return render_template("login.html")

    @app.route("/register", methods=["GET", "POST"])
    def register():
        return render_template("register.html")


