from flask import Blueprint, render_template, url_for, redirect, flash 
from HairSalon.Appointment.forms import FilterAppointmentForm
from HairSalon.Appointment.appointment import Appointment
from HairSalon.OracleDB import database
from flask_login import login_user, logout_user, current_user, login_required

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
    for i in appointmentslist: 
        if i.get_consumer_name() == current_user.get_user_name():
            myappointmentslist.append(i)
    print(myappointmentslist)
    return render_template("appointments.html", form=form, appointments = myappointmentslist)


@Appointment_BP.errorhandler(404)
def page_not_found(e):
    """Function returning a custom404.html"""
    return render_template('custom404.html'), 404