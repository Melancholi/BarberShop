from flask import Blueprint, render_template, url_for, redirect, flash, request
from HairSalon.Users.forms import LoginForm, RegisterForm
from HairSalon.OracleDB import database
from flask_login import login_user, logout_user, current_user, login_required
from HairSalon.Users.User import User
from flask_bcrypt import Bcrypt
import pdb
db = database.Database()
User_BP = Blueprint("User_BP",__name__,url_prefix="/",template_folder="templates")

@User_BP.route("/register", methods=['GET','POST'])
def register():
    """Function returning register.html"""
    form = RegisterForm()
    pdb.set_trace()
    if form.validate_on_submit():
        existing_user = db.get_specific_from_table("SALON_CLIENT",f"USER_NAME={form.user_name.data}")
        if existing_user:
            flash('Username already exists. Please choose a different one.', 'error')
            return redirect(url_for('User_BP.register'))

        hashed_password = _hash_password(form.password.data)
        data = {
            'IS_ACTIVE': form.is_active.data,
            'USER_TYPE': form.user_type.data,
            'ACCESS_LEVEL': form.access_level.data,
            'USER_NAME': form.user_name.data,
            'EMAIL': form.email.data,
            'USER_IMAGE': form.user_image.data,
            'PASSWORD': hashed_password,
            'PHONE_NUMBER': form.phone_number.data,
            'ADDRESS': form.address.data,
            'AGE': form.age.data,
            'PAY_RATE': form.pay_rate.data,
            'SPECIALTY': form.specialty.data
        }
        
        db.add_specific_to_table("SALON_CLIENT", data)
        if db.get_specific_from_table("SALON_CLIENT", f"USER_NAME='{form.user_name.data}'"):
            flash('User registered successfully!', 'success')
        
        flash('Registration failed!', 'error')
        return redirect(url_for('User_BP.register'))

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
            user_exist = db.get_specific_from_table("SALON_CLIENT",f"USER_NAME='{form.user_name.data}'" )
            if user_exist:
                user = User(form.user_name.data)
                if check_password(user.get_password(),form.password.data):
                    login_user(user)
                    flash('login success', 'success')
                    form.user_name.data = ""
                    form.password.data = ""
                    return render_template("login.html", form=form, status="success")
            else:
                flash('login failed', 'error')
                return render_template("login.html", form=form, status="error")
    return render_template("login.html", form=form, status="normal")

def check_password(hash,password):
    b = Bcrypt()
    return b.check_password_hash(hash,password)

@User_BP.route("/logout", methods=['GET','POST'])
def logout():
    """Function returning register.html"""
    logout_user()
    return redirect(url_for('User_BP.login'))

   
    



# if request.method == 'POST':
#         if form.validate_on_submit():
#             new_address = Address(name=form.name.data,street=form.street.data,city=form.city.data,province=form.province.data)
#             for i in addresses:
#                 if i.get_name() == new_address.get_name() and i.get_street() == new_address.get_street() and i.get_city() == new_address.get_city() and i.get_province() == new_address.get_province():
#                     flash('that address already exists', 'error')
#                     return render_template('addresses.html', addresses = addresses, form=form, status='error')
#             for i in addresses:
#                 if i.get_name() == new_address.get_name():
#                     flash('added to the database', 'success')
#                     addresses.append(new_address)
#                     db.add_new_address(new_address.get_name(),new_address.get_street(),new_address.get_city(),new_address.get_province())
#                     return render_template('addresses.html', addresses = addresses, form=form, status='success')
#             flash('username does not exist', 'error')
#             return render_template('addresses.html', addresses = addresses, form=form, status='error')