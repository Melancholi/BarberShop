from flask import Blueprint, render_template, url_for, redirect, flash, request
from HairSalon.Users.forms import LoginForm, RegisterForm
from HairSalon.OracleDB import database
from flask_login import login_user, logout_user, current_user, login_required
from HairSalon.Users.User import User

db = database.Database()
User_BP = Blueprint("User_BP",__name__,url_prefix="/",template_folder="templates")

@User_BP.route("/register", methods=['GET','POST'])
def register():
    """Function returning register.html"""
    form = RegisterForm()
    return render_template("register.html", form=form, status="normal")

@User_BP.route("/login", methods=['GET','POST'])
def login():
    """Function returning login.html"""
    form = LoginForm()
    if request.method == 'POST':
        if form.validate_on_submit():
            user_exist = db.get_specific_from_table("SALON_CLIENT",f"USER_NAME='{form.user_name.data}' AND PASSWORD='{form.password.data}'" )
            if user_exist:
                user = User(form.user_name.data)
                login_user(user)
                flash('login successful!', 'success')
                form.user_name.data = ""
                form.password.data = ""
                return render_template("login.html", form=form, status="success")
            else:
                flash('login failed', 'error')
                return render_template("login.html", form=form, status="error")
    return render_template("login.html", form=form, status="normal")


@User_BP.route("/logout", methods=['GET','POST'])
@login_required
def logout():
    """Function returning that logs out the current user"""
    logout_user()
    return redirect(url_for('User_BP.login'))

   
    



