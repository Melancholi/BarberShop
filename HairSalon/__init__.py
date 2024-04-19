from flask import Flask
from HairSalon.config import Config

def create_instance(config_file=Config):
    app = Flask(__name__)
    app.config.from_object(config_file)

    # from HairSalon.Administration.routes import Administration_BP
    # from HairSalon.Report.routes import Report_BP
    # from HairSalon.Appointment.routes import Appointment_BP
    # from HairSalon.Users.routes import User_BP
    from HairSalon.main.routes import Main_BP
    
    
    # app.register_blueprint(Administration_BP)
    # app.register_blueprint(Report_BP)
    # app.register_blueprint(Appointment_BP)
    # app.register_blueprint(User_BP)
    app.register_blueprint(Main_BP)

    return app