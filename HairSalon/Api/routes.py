from flask import Blueprint, render_template
from flask_restful import Api 

Api_BP  = Blueprint('api', __name__)
api = Api(Api_BP)
