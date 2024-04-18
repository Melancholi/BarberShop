from flask import Flask
from .config import *

def create_instance(config=Config):
    app = Flask(__name__)
    app.config.from_object(Config)