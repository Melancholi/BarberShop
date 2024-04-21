from flask import Blueprint, render_template, abort 

Main_BP = Blueprint("Main_BP",__name__,url_prefix="/",template_folder="templates")


@Main_BP.route("/")
@Main_BP.route("/home")
def home():
    """Function returning home.html"""
    return render_template("home.html")

@Main_BP.route("/about")
def about():
    """Function returning home.html"""
    return render_template("about.html")

@Main_BP.errorhandler(404)
def page_not_found(e):
    """Function returning a custom404.html"""
    return render_template('custom404.html'), 404