from flask import Flask,render_template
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
    
    @app.errorhandler(404)
    def page_not_found(e):
        """Function returning a custom404.html"""
        message = "The requested URL was not found on the server. If you entered the URL manually please check your spelling and try again."
        error = "ERROR 404 NOT FOUND"
        img = "error404.png"
        return render_template('customerror.html',error_message=message,error_status=error,image=img), 404
    
    @app.errorhandler(401)
    def page_not_authorized(e):
        """Function returning a custom401.html"""
        message = "The data returned requires authentication, please login then try again."
        error = "ERROR 401 NOT AUTHORIZED"
        img = "error401.jpg"
        return render_template('customerror.html',error_message=message,error_status=error,image=img), 401
    @app.errorhandler(403)
    def page_not_allowed(e):
        """Function returning a custom403.html"""
        message = "This page requires special permissions that you do not have, contact administration for higher permissions."
        error = "ERROR 403 NOT ALLOWED"
        img = "error403.png"
        return render_template('customerror.html',error_message=message,error_status=error,image=img), 403
    return app

@login_manager.user_loader
def load_user(user_id):
    user = User(user_id)
    return user
