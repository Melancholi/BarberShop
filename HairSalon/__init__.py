from flask import Flask
from flask_login import LoginManager
from HairSalon.Users.User import User
from HairSalon.config import Config

login_manager = LoginManager() 

def create_instance(config_file=Config):
    app = Flask(__name__)
    app.config.from_object(config_file)

    login_manager.init_app(app)
    # from HairSalon.Administration.routes import Administration_BP
    from HairSalon.Api.routes import Api_BP
    from HairSalon.Report.routes import Report_BP
    from HairSalon.Appointment.routes import Appointment_BP
    from HairSalon.Users.routes import User_BP
    from HairSalon.main.routes import Main_BP
    
    # app.register_blueprint(Administration_BP)
    app.register_blueprint(Api_BP)
    app.register_blueprint(Report_BP)
    app.register_blueprint(Appointment_BP)
    app.register_blueprint(User_BP)
    app.register_blueprint(Main_BP)
    return app

@login_manager.user_loader
def load_user(user_id):
    user = User(user_id)
    return user
