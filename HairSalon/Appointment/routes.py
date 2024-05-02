from flask import Blueprint, render_template, url_for, redirect, flash 
from HairSalon.Appointment.forms import *
from HairSalon.Appointment.appointment import Appointment
from HairSalon.OracleDB import database
from flask_login import login_user, logout_user, current_user, login_required
import pdb
db = database.Database()

Appointment_BP = Blueprint("Appointment_BP",__name__,url_prefix="/",template_folder="templates")



@Appointment_BP.route("/appointments", methods=['GET', 'POST'])
def appointments():
    """Function returning home.html"""
    #gets all appointments
    appointmentsTuple = db.get_all_from_table("salon_appointment")
    appointmentslist = []
    for i in appointmentsTuple:
        appointmentslist.append(Appointment(i))

    form = FilterAppointmentForm()
    if form.validate_on_submit():
        # If the user selects all data (no filter) then sorts the whole appointment table
        if form.filter.data == "all":
            foundAppointmentsTuple = db.sort_table("salon_appointment", f"{form.sort.data}")
            sortedAppointmentslist = []
            for i in foundAppointmentsTuple:
                sortedAppointmentslist.append(Appointment(i))
            return render_template("appointments.html", form=form, appointments = sortedAppointmentslist)
        else:
            foundAppointmentsTuple = db.get_specific_from_table("salon_appointment", f"Status = '{form.filter.data}' ORDER BY {form.sort.data}")
            filteredAppointmentslist = []
            for i in foundAppointmentsTuple:
                filteredAppointmentslist.append(Appointment(i))
            return render_template("appointments.html", form=form, appointments = filteredAppointmentslist)
    return render_template("appointments.html", form=form, appointments = appointmentslist)


@Appointment_BP.route("/appointment/<appointment_id>")
@login_required 
#+ add if currentuser.id == appointment_id ....
def appointment(appointment_id):
    """Function returning a specific appointment details of a person"""
    #gets all appointments
    appointmentsTuple = db.get_all_from_table("salon_appointment")
    appointmentslist = []
    for i in appointmentsTuple:
        appointmentslist.append(Appointment(i))

    form = FilterAppointmentForm()
    appointmentTuple = db.get_specific_from_table("salon_appointment", f"appointment_id ={appointment_id}")
    if appointmentTuple == None:
        flash('that appointment does not exist', 'error')
        return render_template("appointments.html", form=form, appointments = appointmentslist, status="error")
    else:
        return render_template('specific_appointment.html', appointment= Appointment(appointmentTuple[0]))

@Appointment_BP.route("/appointment/new", methods=['GET','POST'])
def add_appointment():
    form = AppointmentForm()
    if form.validate_on_submit():
        data = {
            'STATUS': form.status.data,
            'APPROVED': 0,
            'DATE_APPOINT': form.date_appoint.data,
            'SLOT': form.slot.data,
            'VENUE': form.venue.data,
            'CONSUMER_NAME': form.consumer_name.data,
            'PROVIDER_NAME': form.consumer_name.data,
            'NBER_SERVICES': 1
        }
        db.add_specific_to_table('SALON_APPOINTMENT', data)
        if db.get_specific_from_table("SALON_APPOINTMENT", f"CONSUMER_NAME={form.consumer_name.data}"):
            flash('Appointment added successfully!', 'success')
        return redirect(url_for('Appointment_BP.appointments'))
        
    return render_template("add_appointment.html",form=form)

# @Appointment_BP.route("/appointment/update")
# def update_appointment():
#     form = UpdateForm()
    
#     if form.validate_on_submit():
#         appointment = db.get_specific_from_table("SALON_APPOINTMENT", f"APPOINTMENT_ID={form.appointment_id}")
#         if not appointment:
#             

#         # Extracting update data from the request
#         update_data = {
#             
#         }

#         # Updating the appointment
#         db.update_specific_to_table('SALON_APPOINTMENT', update_data, f"APPOINTMENT_ID={appointment_id}")
        
# @Appointment_BP.route("/appointment/")
# def user_appointments():
#     appointments = db.get_specific_from_table("SALON_APPOINTMENT",f"USER_NAME='{current_user}'")
#     return render_template("appointments.html",appointments=appointments)



@Appointment_BP.route("/my-appointments")
def myAppointments():
    """Function returning home.html"""
    #gets all appointments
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
def page_not_found(e):
    """Function returning a custom404.html"""
    return render_template('custom404.html'), 404