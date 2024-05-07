from flask import Blueprint, render_template, url_for, redirect, flash, request
from HairSalon.Users.forms import LoginForm, RegisterForm, EditForm, UpdatePasswordForm
from HairSalon.OracleDB import database
from flask_login import login_user, logout_user, current_user, login_required
from HairSalon.utilities import save_file
from HairSalon.Users.User import User
from flask_bcrypt import Bcrypt
import pdb

db = database.Database()
User_BP = Blueprint("User_BP",__name__,url_prefix="/",template_folder="templates")

@User_BP.route("/register", methods=['GET','POST'])
def register():
    """Function returning register.html"""
    form = RegisterForm()
    if request.method=="POST":
        if form.validate_on_submit():
            existing_user = db.get_specific_from_table("SALON_USER",f"USER_NAME='{form.user_name.data}'")
            if existing_user:
                flash('Username already exists. Please choose a different one.', 'error')
                return redirect(url_for('User_BP.register'))

            hashed_password = _hash_password(form.password.data)
            data = {
                'USER_TYPE': form.user_type.data,
                'USER_NAME': form.user_name.data,
                'EMAIL': form.email.data,
                'PASSWORD': hashed_password,
                'PHONE_NUMBER': form.phone_number.data,
                'ADDRESS': form.address.data,
                'AGE': form.age.data,
                'PAY_RATE': form.pay_rate.data,
                'SPECIALTY': form.specialty.data
            }
            
            db.add_specific_to_table("SALON_USER", data)
            #pdb.set_trace()
            if db.get_specific_from_table("SALON_USER", f"USER_NAME='{form.user_name.data}'"):
                print(f"Successfully added {form.user_name.data}")
                flash('User registered successfully!', 'success')
                return redirect(url_for("User_BP.register"))
            else:
                flash('Registration failed!', 'error')
                return redirect(url_for('User_BP.register'))
        flash('Registration failed! INVALID FIELD', 'error')

    return render_template("register.html", form=form, status="normal")

def _hash_password(password):
    b = Bcrypt()
    return b.generate_password_hash(password).decode("utf-8")


@User_BP.route("/login", methods=['GET','POST'])
def login():
    """Function returning login.html"""
    form = LoginForm()
    if request.method == 'POST':
        if form.validate_on_submit():
            user_exist = db.get_specific_from_table("SALON_USER",f"USER_NAME='{form.user_name.data}'" )
            if user_exist:
                user = User(form.user_name.data)
                if check_password(user.get_password(),form.password.data):
                    login_user(user)
                    flash('login successful!', 'success')
                    return redirect(url_for("Main_BP.home"))
            flash('login failed', 'error')
            return redirect(url_for("User_BP.login"))
    return render_template("login.html", form=form, status="normal")

def check_password(hash,password):
    b = Bcrypt()
    return b.check_password_hash(hash,password)

@User_BP.route("/logout", methods=['GET','POST'])
@login_required
def logout():
    """Function returning that logs out the current user"""
    logout_user()
    return redirect(url_for('User_BP.login'))



@User_BP.route("/edit", methods=['GET','POST'])
@login_required
def edit():
    """Function returning login.html"""
    form = EditForm()

    if request.method == 'POST':
        if form.validate_on_submit():
            if form.profile_image.data:
                new_file_name = save_file(form.profile_image.data)
                data = {
                    'USER_NAME': form.user_name.data,
                    'EMAIL': form.email.data,
                    'PHONE_NUMBER': form.phone_number.data,
                    'ADDRESS': form.address.data,
                    'AGE': form.age.data,
                    'USER_IMAGE': new_file_name
                }
            else :
                data = {
                    'USER_NAME': form.user_name.data,
                    'EMAIL': form.email.data,
                    'PHONE_NUMBER': form.phone_number.data,
                    'ADDRESS': form.address.data,
                    'AGE': form.age.data,
                }
            
            db.update_specific_to_table("salon_user", data, f"USER_ID='{current_user.get_user_id()}'")
            flash('User edited successfully!', 'success')
            return redirect(url_for("Main_BP.home"))
    
    
    form.user_name.data = current_user.get_user_name()
    form.email.data = current_user.get_email()
    form.phone_number.data = current_user.get_phone_number()
    form.address.data = current_user.get_address()
    form.age.data = current_user.get_age()

    pass_form = UpdatePasswordForm()
    if request.method=="POST":
        if pass_form.validate_on_submit():
            if check_password(current_user.get_password(),pass_form.password.data):
                hashed_password = _hash_password(pass_form.new_password.data)
                data = {
                    'PASSWORD': hashed_password,
                }
                db.update_specific_to_table('SALON_USER', data, f"USER_ID = {current_user.get_user_id()}")
                flash('Updated Password successfully!', 'success')
                return redirect(url_for('User_BP.edit'))
            else: 
                flash('Invalid Current Password!', 'error')
                return redirect(url_for('User_BP.edit'))
        flash('Update Password failed! INVALID FIELD', 'error')
        
    return render_template("edit.html", form=form, pass_form=pass_form, status="normal")



@User_BP.route("/admin_user", methods=['GET','POST'])
@login_required
def admin_user():
    """Function giving a list of things an admin user can do such as add, edit, and delete users"""
    
    return render_template("edit.html", form=form, pass_form=pass_form, status="normal")



   
@User_BP.errorhandler(404)
def page_not_found(e):
    """Function returning a custom404.html"""
    return render_template('custom404.html'), 404



