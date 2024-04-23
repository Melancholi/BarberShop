from flask import Blueprint, render_template, url_for, redirect, flash 
from HairSalon.Users.forms import RegisterForm
from HairSalon.Users.register import Register
from HairSalon.OracleDB import database

db = database.Database()
User_BP = Blueprint("User_BP",__name__,url_prefix="/",template_folder="templates")

@User_BP.route("/register")
def register():
    """Function returning register.html"""
    form = RegisterForm()
    return render_template("register.html", form=form)