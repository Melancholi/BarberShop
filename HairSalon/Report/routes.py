from flask import Blueprint, render_template, url_for, redirect, flash, request
from HairSalon.Report.forms import *
from HairSalon.Report.report import Report
from HairSalon.Appointment.appointment import Appointment
from HairSalon.OracleDB import database
from flask_login import login_user, logout_user, current_user, login_required
import pdb
db = database.Database()

Report_BP = Blueprint("Report_BP",__name__,url_prefix="/",template_folder="templates")


@Report_BP.route("/AddReport/<appointment_id>", methods=['GET', 'POST'])
@login_required 
#+ add if currentuser.id == appointment_id ....
def AddReport(appointment_id):
    """Function that adds a report to a perticular appointment"""

    form = ReportForm()
    if request.method == 'POST':
        # if form.validate_on_submit():
        data = {
            "appointment_id" : appointment_id,
            "status" : form.status.data,
            "date_report" : form.date_report.data,
            "feedback_client" : form.feedback_client.data
        }
        db.add_specific_to_table("salon_report", data)
        flash('Report added successfully!','success')
        print("dsadasdasdadadadsadasdasds")
        return redirect(url_for('Report_BP.AddReport', appointment_id = appointment_id))

    return render_template('addreports.html', form = form, status="normal", id = appointment_id)

@Report_BP.route("/MyReport")
@login_required 
#+ add if currentuser.id == appointment_id ....
def MyReport():
    """Function that adds a report to a perticular appointment"""
    #gets all appointments
    appointmentsFromUserTuple = db.get_specific_from_table("salon_appointment", f"consumer_id = {current_user.get_user_id()}")
    appointmentsFromUserList = []
    for j in appointmentsFromUserTuple:
        appointmentsFromUserList.append(Appointment(j))

    reportsTuple = db.get_all_from_table("salon_report")
    reportlist = []
    for i in reportsTuple: 
        report = Report(i)
        for k in appointmentsFromUserList:
            if report.get_appointment_id() == k.get_appointment_id():
                reportlist.append(report)
    return render_template('myreports.html', reports = reportlist)