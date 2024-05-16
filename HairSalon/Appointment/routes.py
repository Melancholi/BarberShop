import pdb
from flask import Blueprint, render_template, url_for, redirect, flash,abort
from HairSalon.Appointment.forms import *
from HairSalon.Appointment.appointment import Appointment
from HairSalon.OracleDB.database import db
from HairSalon.utilities import add_log
from flask_login import login_user, logout_user, current_user, login_required, LoginManager
from datetime import datetime
login_manager = LoginManager()

Appointment_BP = Blueprint("Appointment_BP", __name__,
                           url_prefix="/", template_folder="templates")

def get_user_appointments():
    user_appointments =[]
    if current_user.get_user_type() == "client":
        condition = f"CONSUMER_NAME='{current_user.get_user_name()}'"
    elif current_user.get_user_type() == "professional":
        condition = f"PROVIDER_NAME='{current_user.get_user_name()}'"
    for i in db.get_specific_from_table("SALON_APPOINTMENT",condition):
        user_appointments.append(Appointment(i))
    
    return user_appointments


@Appointment_BP.route("/appointments", methods=['GET', 'POST'])
def appointments():
    """Function returning home.html"""
    # gets all appointments
    appointmentsTuple = db.get_all_from_table("salon_appointment")
    appointmentslist = []
    for i in appointmentsTuple:
        appointmentslist.append(Appointment(i))

    form = FilterAppointmentForm()
    if form.validate_on_submit():
        # If the user selects all data (no filter) then sorts the whole appointment table
        if form.filter.data == "all":
            foundAppointmentsTuple = db.sort_table(
                "salon_appointment", f"{form.sort.data}")
            sortedAppointmentslist = []
            for i in foundAppointmentsTuple:
                sortedAppointmentslist.append(Appointment(i))
            return render_template("appointments.html", form=form, appointments=sortedAppointmentslist)
        else:
            foundAppointmentsTuple = db.get_specific_from_table(
                "salon_appointment", f"Status = '{form.filter.data}' ORDER BY {form.sort.data}")
            filteredAppointmentslist = []
            for i in foundAppointmentsTuple:
                filteredAppointmentslist.append(Appointment(i))
            return render_template("appointments.html", form=form, appointments=filteredAppointmentslist)
    return render_template("appointments.html", form=form, appointments=appointmentslist)


@Appointment_BP.route("/appointment/<int:appointment_id>")
@login_required
# + add if currentuser.id == appointment_id ....
def appointment(appointment_id):
    """Function returning a specific appointment details of a person"""
    # gets all appointments
    appointmentsTuple = db.get_all_from_table("salon_appointment")
    appointmentslist = []
    for i in appointmentsTuple:
        appointmentslist.append(Appointment(i))

    form = FilterAppointmentForm()
    appointmentTuple = db.get_specific_from_table(
        "salon_appointment", f"appointment_id ={appointment_id}")
    if appointmentTuple == None:
        flash('that appointment does not exist', 'error')
        return render_template("appointments.html", form=form, appointments=appointmentslist, status="error")
    else:
        return render_template('specific_appointment.html', appointment=Appointment(appointmentTuple[0]))


@Appointment_BP.route("/appointment/new", methods=['GET', 'POST'])
@login_required
def add_appointment():
    '''Creates a new appointment'''
    username =current_user.get_user_name()
    
    appointment_form = AppointmentForm()
    user_type = current_user.get_user_type()
    if current_user.get_user_type() not in ["super_admin","admin_appoint"]:
        user_appointments = get_user_appointments()
    else:
        user_appointments = []
    if appointment_form.validate_on_submit():
        if appointment_form.date_appoint.data < datetime.today().date():
            flash("Date cannot be before today!","error")
            return redirect(url_for("Appointment_BP.add_appointment"))
        data = get_specific_appointment_data(appointment_form,user_type,username)
        data_appointment = {
            'STATUS': "Scheduled",
            'APPROVED': 0,
            'DATE_APPOINT': appointment_form.date_appoint.data,
            'SLOT': appointment_form.slot.data,
            'VENUE': appointment_form.venue.data,
            'CONSUMER_ID': data[2],
            'PROVIDER_ID': data[3],
            'CONSUMER_NAME': data[0],
            'PROVIDER_NAME': data[1],
            'NBER_SERVICES': 1
        }
        db.add_specific_to_table('SALON_APPOINTMENT', data_appointment)
        appoint_id = db.get_specific_field_from_table("MAX(APPOINTMENT_ID)","SALON_APPOINTMENT",f"CONSUMER_NAME='{data_appointment['CONSUMER_NAME']}' AND DATE_APPOINT=TO_DATE('{data_appointment['DATE_APPOINT']}','YYYY-MM-DD') AND PROVIDER_NAME='{data_appointment['PROVIDER_NAME']}'")[0]
        data_service = {
            'APPOINTMENT_ID': appoint_id,
            'SERVICE_NAME': appointment_form.service_name.data,
            'SERVICE_PRICE': appointment_form.service_price.data,
            'SERVICE_MATERIALS': appointment_form.service_materials.data
        }
        db.add_specific_to_table("SALON_SERVICE",data_service)
        if db.get_specific_from_table("SALON_APPOINTMENT",f"CONSUMER_NAME='{data_appointment['CONSUMER_NAME']}' AND DATE_APPOINT=TO_DATE('{data_appointment['DATE_APPOINT']}','YYYY-MM-DD') AND PROVIDER_NAME='{data_appointment['PROVIDER_NAME']}'"):
            flash('Appointment created!', 'success')
            if user_type == 'client' or user_type == 'professional':
                return redirect(url_for('Appointment_BP.my_appointments'))
            elif user_type == 'admin_appoint' or user_type == 'super_admin':
                add_log(current_user.get_user_id(), "SALON_APPOINTMENT", "INSERT", f"Created new appointment")
                return redirect(url_for('Administration_BP.admin_appointment'))
            else:
                return redirect(url_for('Appointment_BP.appointments'))
        flash('Adding appointment failed!', 'error')
        return redirect(url_for('Appointment_BP.add_appointment'))
    return render_template("add_appointment.html", appointment_form=appointment_form, user_appointments=user_appointments, user_type=user_type, status="normal")

def get_specific_appointment_data(appointment_form,user_type,username):
    """Returns an array containing data about the customer and service provider depending on the user type"""
    data = []
    if user_type == "professional":
        consumer_name = appointment_form.customer_name.data
        provider_name = username
        consumer_id =db.get_specific_field_from_table("USER_ID","SALON_USER",f"USER_NAME='{consumer_name}'")[0]
        provider_id =db.get_specific_field_from_table("USER_ID","SALON_USER",f"USER_NAME='{provider_name}'")[0]
    elif user_type == "super_admin" or user_type == "admin_appoint":
        consumer_name = appointment_form.customer_name.data
        provider_name = appointment_form.provider_name.data
        consumer_id =db.get_specific_field_from_table("USER_ID","SALON_USER",f"USER_NAME='{consumer_name}'")[0]
        provider_id =db.get_specific_field_from_table("USER_ID","SALON_USER",f"USER_NAME='{provider_name}'")[0]
    else:
        consumer_name = username
        provider_name = appointment_form.provider_name.data
        consumer_id =db.get_specific_field_from_table("USER_ID","SALON_USER",f"USER_NAME='{consumer_name}'")[0]
        provider_id =db.get_specific_field_from_table("USER_ID","SALON_USER",f"USER_NAME='{provider_name}'")[0]
    data.append(consumer_name)
    data.append(provider_name)
    data.append(consumer_id)
    data.append(provider_id)
    return data
    
@Appointment_BP.route("/appointment/<int:appointment_id>/update",methods=['GET','POST'])
@login_required
def update_appointment(appointment_id):
    '''Updates the appointment'''
    form = UpdateForm()
    
    appointment = Appointment(db.get_specific_from_table("SALON_APPOINTMENT",f"APPOINTMENT_ID={appointment_id}")[0])
    if appointment==None:
        return abort(404)
    
    if form.validate_on_submit():
        
        update_data = {
            "STATUS": form.status.data,
            "DATE_APPOINT": form.date_appoint.data,
            "SLOT": form.slot.data,
            "VENUE": form.venue.data,
            "CONSUMER_NAME": form.consumer_name.data,
            "PROVIDER_NAME": form.provider_name.data
        }

        db.update_specific_to_table('SALON_APPOINTMENT', update_data, f"APPOINTMENT_ID={appointment_id}")

        flash('Appointment updated successfully', 'success')
        if current_user.get_user_type() == "super_admin" or current_user.get_user_type() == "admin_appoint":
            add_log(current_user.get_user_id(), "SALON_APPOINTMENT", "UPDATE", f"Updated appointment {appointment_id}")
        return redirect(url_for('Appointment_BP.appointment', appointment_id=appointment_id))
    else:
        appointment = Appointment(db.get_specific_from_table("SALON_APPOINTMENT", f"APPOINTMENT_ID={appointment_id}")[0])
        if appointment:
            form.appointment_id.data = appointment.get_appointment_id()
            form.status.data = appointment.get_status()
            form.date_appoint.data = appointment.get_date_appoint()
            form.slot.data = appointment.get_slot()
            form.venue.data = appointment.get_venue()
            form.consumer_name.data = appointment.get_consumer_name()
            form.provider_name.data = appointment.get_provider_name()
            
    return render_template('update_appointment.html', form=form)

@Appointment_BP.route("/appointment/<int:appointment_id>/delete")
@login_required
def delete_appointment(appointment_id):
    '''After verification , deletes the appointment and related data'''
    appointment = Appointment(db.get_specific_from_table("SALON_APPOINTMENT",f"APPOINTMENT_ID={appointment_id}")[0])
    if appointment==None:
        return abort(404)
    user_type = current_user.get_user_type()
    #Deletes child rows before deleting parent data
    db.delete_specific_from_table("SALON_SERVICE",f"APPOINTMENT_ID={appointment_id}")
    db.delete_specific_from_table("SALON_REPORT",f"APPOINTMENT_ID={appointment_id}")
    db.delete_specific_from_table("SALON_APPOINTMENT",f"APPOINTMENT_ID={appointment_id}")
    if db.get_specific_from_table("SALON_APPOINTMENT",f"APPOINTMENT_ID={appointment_id}") == []:
        flash("Appointment deleted!","success")
        if user_type == 'client' or user_type == 'professional':
                return redirect(url_for('Appointment_BP.my_appointments'))
        elif user_type == 'admin_appoint' or user_type == 'super_admin':
            add_log(current_user.get_user_id(), "SALON_APPOINTMENT", "DELETE", f"Removed appointment {appointment_id}")
            return redirect(url_for('Administration_BP.admin_appointment'))
        else:
            return redirect(url_for('Appointment_BP.appointments'))
    else:
        flash("Appointment failed to delete!", "error")
        return redirect(url_for("Appointment_BP.appointment",appointment_id=appointment_id))

@Appointment_BP.route("/my-appointments")
def my_appointments():
    """Function returning home.html"""
    # gets all appointments
    appointmentsTuple = db.get_all_from_table("salon_appointment")
    appointmentslist = []
    for i in appointmentsTuple:
        appointmentslist.append(Appointment(i))

    form = FilterAppointmentForm()

    myappointmentslist = []
    if current_user.get_user_type() == "client":
        for i in appointmentslist: 
            if i.get_consumer_name() == current_user.get_user_name():
                myappointmentslist.append(i)
    if current_user.get_user_type() == "professional":
        for i in appointmentslist: 
            if i.get_provider_id() == current_user.get_user_id():
                myappointmentslist.append(i)
    return render_template("appointments.html", form=form, appointments = myappointmentslist)


@Appointment_BP.errorhandler(404)
def page_not_found404(e):
    """Function returning a custom404.html"""
    return render_template('custom404.html'), 404

@Appointment_BP.errorhandler(403)
def page_not_found403(e):
    """Function returning a custom403.html"""
    return render_template('custom403.html'), 403
    