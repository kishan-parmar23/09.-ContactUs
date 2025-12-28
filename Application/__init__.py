from flask import Flask
from .Module1 import Add

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "Hello, the output of Add() is: {}".format(Add())