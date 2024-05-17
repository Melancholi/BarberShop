from flask import Blueprint, render_template, url_for, redirect, flash, request, abort
from HairSalon.Administration.forms import FilterUserForm
from HairSalon.OracleDB.database import db
from flask_login import current_user, login_required
from HairSalon.utilities import add_log
from HairSalon.Users.User import User
from HairSalon.Appointment.appointment import Appointment
from markupsafe import escape

Administration_BP = Blueprint("Administration_BP", __name__, url_prefix="/administration", template_folder="templates")

@Administration_BP.route("/admin_user/<int:user_id>", methods=['GET', 'POST'])
@login_required
def admin_user(user_id):
    """Function giving a list of things an admin user can do such as add, edit, and delete users"""
    safe_id = int(escape(user_id))
    
    # Sets the condition based on the user type or aborts if the user is neither
    if current_user.get_user_type() == "admin_user":
        userQuery = "ACCESS_LEVEL = 1"
    elif current_user.get_user_type() == "super_admin":
        userQuery = f"USER_ID != {current_user.get_user_id()}"
    else:
        abort(403)

    usersTuple = None
    form = FilterUserForm()
    if form.validate_on_submit():
        if form.filter.data != "all":
            # Fetches the data using the form condition and what the user is allowed
            usersTuple = db.get_specific_from_table("SALON_USER", f"{userQuery} AND USER_TYPE = '{form.filter.data}'")
    
    # If the tuple still isn't set, queries
    if usersTuple == None:
        usersTuple = db.get_specific_from_table("SALON_USER", userQuery)

    user = db.get_specific_from_table("SALON_USER", f"USER_ID='{safe_id}'")
    return render_template("admin_user.html", user=User(user[0][4]), users=usersTuple, user_id=safe_id, form=form, status="normal")

@Administration_BP.route("/warn_user/<int:user_id>", methods=['GET', 'POST'])
@login_required
def warn_user(user_id):
    """Function responsible for adding a warning for a given user"""
    safe_id = int(escape(user_id))

    # If the user isn't admin user or super admin aborts
    if current_user.get_user_type() != "admin_user" and current_user.get_user_type() != "super_admin":
        abort(403)

    existing_username = db.get_specific_from_table("SALON_USER", f"USER_ID={safe_id}")[0][4]
    existing_user = User(existing_username)
    warninglevel = existing_user.get_warning_level()
    data = {'WARNING_LEVEL': warninglevel + 1}
    db.update_specific_to_table("SALON_USER", data, f"USER_ID='{safe_id}'")
    add_log(current_user.get_user_id(), "SALON_USER", "UPDATE", f"Warned user {safe_id}: current warnings {warninglevel + 1}")

    # If the user is warned 3 times blocks them
    if warninglevel + 1 == 3:
        return redirect(url_for('Administration_BP.block_user', user_id=safe_id))
    return redirect(url_for('Administration_BP.admin_user', user_id=safe_id))  

@Administration_BP.route("/block_user/<int:user_id>", methods=['GET', 'POST'])
@login_required
def block_user(user_id):
    """Function responsible for blocking a user by making them inactive"""
    safe_id = int(escape(user_id))

    # If the user isn't admin user or super admin aborts
    if current_user.get_user_type() != "admin_user" and current_user.get_user_type() != "super_admin":
        abort(403)
    data = {'IS_ACTIVE': "0"}
    db.update_specific_to_table("SALON_USER", data, f"USER_ID='{safe_id}'")
    add_log(current_user.get_user_id(), "SALON_USER", "UPDATE", f"Blocked user {safe_id}")
    return redirect(url_for('Administration_BP.admin_user', user_id=safe_id)) 

@Administration_BP.route("/unblock_user/<int:user_id>", methods=['GET', 'POST'])
@login_required
def unblock_user(user_id):
    """Function that allows admin to make a user active again after they've been blocked (also resets warnings to 0)"""
    safe_id = int(escape(user_id))
    
    # If the user isn't admin user or super admin aborts
    if current_user.get_user_type() != "admin_user" and current_user.get_user_type() != "super_admin":
        abort(403)
    data = {'IS_ACTIVE': "1"}
    db.update_specific_to_table("SALON_USER", data, f"USER_ID='{safe_id}'")
    add_log(current_user.get_user_id(), "SALON_USER", "UPDATE", f"Unblocked user {safe_id}")
    data1 = {'WARNING_LEVEL': "0"}
    db.update_specific_to_table("SALON_USER", data1, f"USER_ID='{safe_id}'")
    return redirect(url_for('Administration_BP.admin_user', user_id=safe_id)) 

@Administration_BP.route("/admin_appoint/", methods=['GET', 'POST'])
@login_required
def admin_appointment():
    """Function which shows a list of all appointments and things admin appoint can do, 
    such as add/edit/delete appointments and reports"""
    # If the user isn't admin appoint or super admin aborts
    if current_user.get_user_type() != "admin_appoint" and current_user.get_user_type() != "super_admin":
        abort(403)
    appointmentData = db.get_all_from_table("SALON_APPOINTMENT")
    appointments = [Appointment(appointment) for appointment in appointmentData]
    return render_template("admin_appoint.html", appointments=appointments, status="normal")

@Administration_BP.route("/update_appointment/<int:appointment_id>", methods=['GET', 'POST'])
@login_required
def update_appointment(appointment_id):
    '''Redirects to the update appointment screen'''
    safe_id = int(escape(appointment_id))

    # If the user isn't admin appoint or super admin aborts
    if current_user.get_user_type() != "admin_appoint" and current_user.get_user_type() != "super_admin":
        abort(403)
    return redirect(url_for("Appointment_BP.update_appointment", appointment_id=safe_id))

@Administration_BP.route("/delete_appointment/<int:appointment_id>", methods=['GET', 'POST'])
@login_required
def delete_appointment(appointment_id):
    '''After verification, deletes the appointment and related data'''
    safe_id = int(escape(appointment_id)) 

    # If the user isn't admin appoint or super admin aborts
    if current_user.get_user_type() != "admin_appoint" and current_user.get_user_type() != "super_admin":
        abort(403)
    # Checks that the appointment exists 
    if db.get_specific_from_table("SALON_APPOINTMENT", f"APPOINTMENT_ID={safe_id}") == []:
        flash('Appointment not found', 'error')
        return redirect(url_for('Administration_BP.admin_appointment'))
    
    # Deletes child rows before deleting parent data
    db.delete_specific_from_table("SALON_SERVICE", f"APPOINTMENT_ID={safe_id}")
    db.delete_specific_from_table("SALON_REPORT", f"APPOINTMENT_ID={safe_id}")
    db.delete_specific_from_table("SALON_APPOINTMENT", f"APPOINTMENT_ID={safe_id}")
    if db.get_specific_from_table("SALON_APPOINTMENT", f"APPOINTMENT_ID={safe_id}") == []:
        flash("Appointment deleted!", "success")
        return redirect(url_for("Administration_BP.admin_appointment"))
    else:
        flash("Appointment failed to delete!", "error")
        return redirect(url_for("Administration_BP.admin_appointment"))

@Administration_BP.route("/super_admin")
@login_required
def super_admin():
    '''Displays features super admin has access to (admin user, admin appoint, and viewing logs)'''
    return render_template('super_admin.html')

@Administration_BP.route("/logs")
@login_required
def all_logs():
    '''Displays a list of all logs for super admin to view'''
    # If the user isn't super admin aborts
    if current_user.get_user_type() != "super_admin":
        abort(403)
    logs = db.sort_table("LOG_TABLE", "LogId DESC")
    return render_template("all_logs.html", logs=logs)