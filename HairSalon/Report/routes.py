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

    form = AddReportForm()
    if request.method == 'POST':
        # if form.validate_on_submit():
        data = {
            "appointment_id" : appointment_id,
            "status" : form.status.data,
            "date_report" : form.date_report.data,
            "feedback_client" : form.feedback.data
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
    if current_user.get_user_type() == "professional":
        appointmentsFromUserTuple = db.get_specific_from_table("salon_appointment", f"provider_id = {current_user.get_user_id()}")
        appointmentsFromUserList = []
        for j in appointmentsFromUserTuple:
            appointmentsFromUserList.append(Appointment(j))

        reportsTuple = db.get_all_from_table("salon_report")
        reportlist = []
        for i in reportsTuple: 
            report = Report(i)
            for k in appointmentsFromUserList:
                if report.get_appointment_id() == k.get_appointment_id() and report.get_feedback_professional() is not None:
                    reportlist.append(report)
        return render_template('myreports.html', reports = reportlist)
    else:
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



@Report_BP.route("/ReplyReports/<appointment_id>", methods=['GET', 'POST'])
@login_required 
#+ add if currentuser.id == appointment_id ....
def ReplyReports(appointment_id):
    """Function that adds a report to a perticular appointment"""
    appointmentsFromUserTuple = db.get_specific_from_table("salon_appointment", f"provider_id = {current_user.get_user_id()}")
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

    form = ReplyReportForm()

    return render_template('addreports.html', status="normal", reports = reportlist, form = form)

@Report_BP.route("/ReplyReport/<report_id>", methods=['GET', 'POST'])
@login_required 
#+ add if currentuser.id == appointment_id ....
def ReplyReport(report_id):
    """Function that adds a report to a perticular appointment"""
    form = ReplyReportForm()
    if request.method == 'POST':
        if form.validate_on_submit():
            data = {
                "date_report" : form.date_report.data,
                "feedback_professional" : form.feedback.data
            }
            db.update_specific_to_table("salon_report", data, f"report_id = {report_id}")
            flash('Report added successfully!','success')
            return redirect(url_for('Appointment_BP.myAppointments'))
    return render_template('respondreport.html', form = form, report_id = report_id)


