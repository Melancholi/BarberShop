from flask import Blueprint, render_template
from HairSalon.OracleDB.database import db
from HairSalon.Users.User import User
Main_BP = Blueprint("Main_BP",__name__,url_prefix="/",template_folder="templates")


@Main_BP.route("/")
@Main_BP.route("/home")
def home():
    """Function returning home.html"""
    return render_template("home.html")

@Main_BP.route("/about")
def about():
    """Function returning home.html"""
    listOwners = []
    [listOwners.append(User(owner[4])) for owner in db.get_specific_from_table("SALON_USER","USER_TYPE='owner'")]
    return render_template("about.html",users=listOwners)

@Main_BP.route("/api")
def api():
    """Function returning api_doc.html"""
    return render_template("api_doc.html")

@Main_BP.errorhandler(404)
def page_not_found(e):
    """Function returning a custom404.html"""
    return render_template('custom404.html'), 404