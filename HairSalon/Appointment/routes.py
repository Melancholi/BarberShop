from flask import Blueprint, render_template, url_for, redirect, flash 
from HairSalon.Appointment.forms import FilterAppointmentForm
from HairSalon.Appointment.appointment import Appointment
from HairSalon.OracleDB import database
from flask_login import login_user, logout_user, current_user, login_required

db = database.Database()

Appointment_BP = Blueprint("Appointment_BP",__name__,url_prefix="/",template_folder="templates")

appointmentsTuple = db.get_all_from_table("salon_appointment")
appointmentslist = []
for i in appointmentsTuple:
    appointmentslist.append(Appointment(i))

@Appointment_BP.route("/appointments")
def appointments():
    """Function returning home.html"""
    form = FilterAppointmentForm()
    return render_template("appointments.html", form=form, appointments = appointmentslist)


@Appointment_BP.route("/appointment/<appointment_id>")
@login_required 
#+ add if currentuser.id == appointment_id ....
def appointment(appointment_id):
    """Function returning a specific appointment details of a person"""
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
    form = FilterAppointmentForm()
    
    return render_template("appointments.html", form=form, appointments = appointmentslist)


@Appointment_BP.errorhandler(404)
def page_not_found(e):
    """Function returning a custom404.html"""
    return render_template('custom404.html'), 404