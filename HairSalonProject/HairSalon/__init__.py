from flask import Flask, Blueprint, url_for,render_template,redirect,abort
from .config import *

def create_instance(config=Config):
    app = Flask(__name__)
    from HairSalon.Administration.routes import Administration_BP
    from HairSalon.Report.routes import Report_BP
    from HairSalon.Appointment.routes import Appointment_BP
    from HairSalon.Users.routes import User_BP
    from HairSalon.main.routes import Main_BP
    app.config.from_object(Config)
    
    app.register_blueprint(Administration_BP)
    app.register_blueprint(Report_BP)
    app.register_blueprint(Appointment_BP)
    app.register_blueprint(User_BP)
    app.register_blueprint(Main_BP)

    return app