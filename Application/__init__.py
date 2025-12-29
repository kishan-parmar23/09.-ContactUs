from flask import Flask, render_template
from .Module1 import Add

app = Flask(__name__)

@app.route("/ContactUs", methods=["GET"])
def hello_world():
    return  render_template("ContactUs.html")