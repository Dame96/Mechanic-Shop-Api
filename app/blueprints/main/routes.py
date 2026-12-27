from flask import request 
from . import main_bp






@main_bp.route("/", methods=['GET'])
def index_page():

    if request.method == 'GET':

        return {"message": "Welcome to the Mechanic Shop API!"}, 200

