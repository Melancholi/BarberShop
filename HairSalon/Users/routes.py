from flask import Blueprint, render_template, url_for, redirect, flash, request, abort
from markupsafe import escape
from HairSalon.Users.forms import LoginForm, RegisterForm, EditForm, UpdatePasswordForm, AdminRegisterForm
from HairSalon.OracleDB.database import db
from flask_login import login_user, logout_user, current_user, login_required
from HairSalon.utilities import add_log, save_file
from HairSalon.Users.User import User
from HairSalon.Appointment.appointment import Appointment
from flask_bcrypt import Bcrypt
import pdb

User_BP = Blueprint("User_BP",__name__,url_prefix="/",template_folder="templates")

@User_BP.route("/register", methods=['GET','POST'])
def register():
    """Function returning register.html"""
    form = RegisterForm()
    try:
        if current_user.get_user_type() == "super_admin":
            form = AdminRegisterForm()
    except:
            pass 
    if request.method=="POST":
        if form.validate_on_submit():
            existing_user = db.get_specific_from_table("SALON_USER",f"USER_NAME='{form.user_name.data}'")
            if existing_user:
                flash('Username already exists. Please choose a different one.', 'error')
                return redirect(url_for('User_BP.register'))

            hashed_password = _hash_password(form.password.data)

            user_type = form.user_type.data
            if user_type == 'admin_appoint' or user_type == 'admin_user':
                access_level = 2
                type = "admin"
            else:
                access_level = 1
                type = "user"

            data = {
                'USER_TYPE': user_type,
                'ACCESS_LEVEL': access_level,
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
        
            if db.get_specific_from_table("SALON_USER", f"USER_NAME='{form.user_name.data}'"):
                user= User(form.user_name.data)
                if current_user.is_authenticated:
                    flash('User registered successfully!', 'success')
                    add_log(current_user.get_user_id(), "SALON_USER", "INSERT", f"Added {type} {user.get_user_id()}")
                    return redirect(url_for('Administration_BP.admin_user', user_id=current_user.get_user_id()))
                else:
                    login_user(user)
                    flash('User registered successfully!', 'success')
                    return redirect(url_for("User_BP.register"))
            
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
                    if user.get_is_active() == 0:
                        flash('Account is blocked!', 'error')
                        return redirect(url_for('User_BP.login'))
                    else:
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



@User_BP.route("/edit/<int:user_id>", methods=['GET','POST'])
@login_required
def edit(user_id):
    """Function returning login.html"""
    safe_id = escape(user_id)
    
    if current_user.get_user_type() != "admin_user" and current_user.get_user_type() != "super_admin" and current_user.get_user_id() != int(safe_id):
        abort(403)

    existing_data = db.get_specific_from_table("SALON_USER",f"USER_ID={safe_id}")
    if existing_data == []:
        flash('This user does not exist','error')
        return redirect(url_for('Main_BP.home'))
    else:
        existing_user = User(existing_data[0][4])

    form = EditForm()
    
    if request.method == 'POST':
        if form.validate_on_submit():
            if form.profile_image.data:
                new_file_name = save_file(form.profile_image.data)
                data = {
                    'EMAIL': form.email.data,
                    'PHONE_NUMBER': form.phone_number.data,
                    'ADDRESS': form.address.data,
                    'AGE': form.age.data,
                    'USER_IMAGE': new_file_name
                }
            else :
                data = {
                    'EMAIL': form.email.data,
                    'PHONE_NUMBER': form.phone_number.data,
                    'ADDRESS': form.address.data,
                    'AGE': form.age.data,
                }
            
            db.update_specific_to_table("salon_user", data, f"USER_ID='{existing_user.get_user_id()}'")
            flash('User edited successfully!', 'success')
            if current_user.get_user_type() == "super_admin" or current_user.get_user_type() == "admin_user":
                add_log(current_user.get_user_id(), "SALON_USER", "UPDATE", f"Updated user {existing_user.get_user_id()}'s profile")
            return redirect(url_for("Main_BP.home"))
    
    
    form.email.data = existing_user.get_email()
    form.phone_number.data = existing_user.get_phone_number()
    form.address.data = existing_user.get_address()
    form.age.data = existing_user.get_age()

    pass_form = UpdatePasswordForm()
   
      
    if request.method=="POST":
        if pass_form.validate_on_submit():
            if current_user.get_user_type() == "admin_user" or current_user.get_user_type() == "super_admin":
                hashed_password = _hash_password(pass_form.new_password.data)
                data = {
                    'PASSWORD': hashed_password,
                }
                db.update_specific_to_table('SALON_USER', data, f"USER_ID = {existing_user.get_user_id()}")
                flash('Updated Password successfully!', 'success')
                return redirect(url_for('Administration_BP.admin_user', user_id=current_user.get_user_id()))
            else:
                if check_password(existing_user.get_password(),pass_form.password.data):
                    hashed_password = _hash_password(pass_form.new_password.data)
                    data = {
                        'PASSWORD': hashed_password,
                    }
                    db.update_specific_to_table('SALON_USER', data, f"USER_ID = {existing_user.get_user_id()}")
                    flash('Updated Password successfully!', 'success')
                    if current_user.get_user_type() == "super_admin" or current_user.get_user_type() == "admin_user":
                        add_log(current_user.get_user_id(), "SALON_USER", "UPDATE", f"Updated user {existing_user.get_user_id()}'s password")
                    return redirect(url_for('User_BP.edit', user_id=existing_user.get_user_id()))
                else: 
                    flash('Invalid Current Password!', 'error')
                    return redirect(url_for('User_BP.edit', user_id=existing_user.get_user_id()))
        flash('Update Password failed! INVALID FIELD', 'error')
        
    return render_template("edit.html", form=form, pass_form=pass_form, id=safe_id, status="normal")

@User_BP.route("/delete_user/<int:user_id>", methods=['GET','POST'])
@login_required
def delete_user(user_id):
    """Function giving a list of things an admin user can do such as add, edit, and delete users"""
    safe_id = escape(user_id)

    if current_user.get_user_type() != "admin_user" and current_user.get_user_type() != "super_admin" and current_user.get_user_id() != user_id:
        abort(403)
    db.delete_specific_from_table("salon_user",f"USER_ID='{safe_id}'")
    flash('Removed user successfully!', 'success')
    if current_user.get_user_type() == "client" or current_user.get_user_type() == "professional":
        logout_user()
        return redirect(url_for('Main_BP.home'))
    elif current_user.get_user_id() == safe_id:
        add_log(current_user.get_user_id(), "SALON_USER", "DELETE", f"Deleted own account")
        logout_user()
        return redirect(url_for('Main_BP.home'))
    else:
        add_log(current_user.get_user_id(), "SALON_USER", "DELETE", f"Removed user {safe_id}")
    return redirect(url_for('Administration_BP.admin_user', user_id = current_user.get_user_id())) 

@User_BP.errorhandler(404)
def page_not_found(e):
    """Function returning a custom404.html"""
    return render_template('custom404.html'), 404



