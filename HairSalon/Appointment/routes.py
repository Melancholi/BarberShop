from flask import Blueprint, render_template 

Appointment_BP = Blueprint("Appointment_BP",__name__,url_prefix="/appointment")

@Appointment_BP.route("/home")
def home():
    """Function returning home.html"""
    return render_template("all.html")

@Appointment_BP.errorhandler(404)
def page_not_found(e):
    """Function returning a custom404.html"""
    return render_template('custom404.html'), 404