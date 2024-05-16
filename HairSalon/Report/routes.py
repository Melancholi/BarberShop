from flask import Blueprint, render_template, url_for, redirect, flash, request
from markupsafe import escape
from HairSalon.Report.forms import *
from HairSalon.Report.report import Report
from HairSalon.Appointment.appointment import Appointment
from HairSalon.OracleDB.database import db
from flask_login import login_user, logout_user, current_user, login_required
import pdb

from HairSalon.utilities import add_log

Report_BP = Blueprint("Report_BP",__name__,url_prefix="/",template_folder="templates")


@Report_BP.route("/AddReport/<int:appointment_id>", methods=['GET', 'POST'])
@login_required 
def AddReport(appointment_id):
    """Function that adds a report to a perticular appointment"""
    safe_id = int(escape(appointment_id))

    if db.get_specific_from_table("SALON_APPOINTMENT",f"APPOINTMENT_ID={safe_id}")==[]:
        flash('Appointment not found','error')
        if current_user.get_user_type() == 'client' or current_user.get_user_type() == 'professional':
            return redirect(url_for('Appointment_BP.my_appointments'))
        elif current_user.get_user_type() == 'admin_appoint' or current_user.get_user_type() == 'super_admin':
            return redirect(url_for('User_BP.admin_appointment'))
        else:
            return redirect(url_for('Appointment_BP.appointments'))
    form = AddReportForm()
    if request.method == 'POST':
        if form.validate_on_submit():
            data = {
                "appointment_id" : safe_id,
                "status" : form.status.data,
                "date_report" : form.date_report.data,
                "feedback_client" : form.feedback.data
            }
            db.add_specific_to_table("salon_report", data)
            flash('Report added successfully!','success')
            if current_user.get_user_type() == "super_admin" or current_user.get_user_type() == "admin_appoint":
                add_log(current_user.get_user_id(), "SALON_REPORT", "INSERT", f"Added report for appointment {safe_id}")
            return redirect(url_for('Report_BP.AddReport', appointment_id = safe_id))

    return render_template('addreports.html', form = form, status="normal", id = safe_id, form_type="add")

@Report_BP.route("/MyReport")
@login_required 
def MyReport():
    """Function that adds a report to a perticular appointment"""
    if current_user.get_user_type() == "professional" or current_user.get_user_type() == "admin_appoint":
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



@Report_BP.route("/ReplyReports/<int:appointment_id>", methods=['GET', 'POST'])
@login_required 
#+ add if currentuser.id == appointment_id ....
def ReplyReports(appointment_id):
    """Function that adds a report to a perticular appointment"""
    safe_id = int(escape(appointment_id))

    if db.get_specific_from_table("SALON_APPOINTMENT",f"APPOINTMENT_ID={safe_id}")==[]:
        flash('Appointment not found','error')
        if current_user.get_user_type() == 'client' or current_user.get_user_type() == 'professional':
            return redirect(url_for('Appointment_BP.my_appointments'))
        elif current_user.get_user_type() == 'admin_appoint' or current_user.get_user_type() == 'super_admin':
            return redirect(url_for('User_BP.admin_appointment'))
        else:
            return redirect(url_for('Appointment_BP.appointments'))
        
    form = ReplyReportForm()
    if current_user.get_user_type() != "super_admin" and current_user.get_user_type() != "admin_appoint":
        appointmentsFromUserTuple = db.get_specific_from_table("salon_appointment", f"provider_id = {current_user.get_user_id()}")
        appointmentsFromUserList = [Appointment(j) for j in appointmentsFromUserTuple]

    reportsTuple = db.get_all_from_table("salon_report")
    reportlist = []
    for i in reportsTuple: 
        report = Report(i)
        if current_user.get_user_type() != "super_admin" and current_user.get_user_type() != "admin_appoint":
            for k in appointmentsFromUserList:
                if report.get_appointment_id() == k.get_appointment_id():
                    reportlist.append(report)
        else:
            if report.get_appointment_id() == safe_id:
                reportlist.append(report)

    return render_template('addreports.html', status="normal", reports = reportlist, form = form,form_type="reply")

@Report_BP.route("/ReplyReport/<int:report_id>", methods=['GET', 'POST'])
@login_required 
#+ add if currentuser.id == appointment_id ....
def ReplyReport(report_id):
    """Function that adds a report to a perticular appointment"""
    safe_id = int(escape(report_id))

    if db.get_specific_from_table("SALON_REPORT",f"REPORT_ID={safe_id}")==[]:
        flash('Report not found','error')
        if current_user.get_user_type() == 'client' or current_user.get_user_type() == 'professional':
            return redirect(url_for('Appointment_BP.my_appointments'))
        elif current_user.get_user_type() == 'admin_appoint' or current_user.get_user_type() == 'super_admin':
            return redirect(url_for('User_BP.admin_appointment'))
        else:
            return redirect(url_for('Appointment_BP.appointments'))
        
    form = ReplyReportForm()
    if request.method == 'POST':
        if form.validate_on_submit():
            data = {
                "date_report" : form.date_report.data,
                "feedback_professional" : form.feedback.data
            }
            db.update_specific_to_table("salon_report", data, f"report_id = {safe_id}")
            flash('Report added successfully!','success')
            if current_user.get_user_type() == "super_admin" or current_user.get_user_type() == "admin_appoint":
                add_log(current_user.get_user_id(), "SALON_REPORT", "UPDATE", f"Added pro feedback to report {safe_id}")
                return redirect(url_for('Administration_BP.admin_appointment'))
            return redirect(url_for('Administration_BP.my_appointments'))
    return render_template('respondreport.html', form = form, report_id = safe_id)

@Report_BP.route("/EditReports/<int:appointment_id>", methods=['GET'])
@login_required 
def EditReports(appointment_id):
    """Function that lists all reports the user can edit"""
    safe_id = int(escape(appointment_id))

    if db.get_specific_from_table("SALON_APPOINTMENT",f"APPOINTMENT_ID={safe_id}")==[]:
        flash('Appointment not found','error')
        if current_user.get_user_type() == 'client' or current_user.get_user_type() == 'professional':
            return redirect(url_for('Appointment_BP.my_appointments'))
        elif current_user.get_user_type() == 'admin_appoint' or current_user.get_user_type() == 'super_admin':
            return redirect(url_for('User_BP.admin_appointment'))
        else:
            return redirect(url_for('Appointment_BP.appointments'))
        
    reportlist = []
    if current_user.get_user_type() == "client":
        appointments = db.get_specific_from_table("SALON_APPOINTMENT", f"appointment_id = {safe_id} AND consumer_id = {current_user.get_user_id()}")
        if appointments:
            reports = db.get_specific_from_table("SALON_REPORT", f"appointment_id = {safe_id}")
            for report in reports:
                reportlist.append(Report(report))
    elif current_user.get_user_type() == "professional":
        appointments = db.get_specific_from_table("SALON_APPOINTMENT", f"appointment_id = {safe_id} AND provider_id = {current_user.get_user_id()}")
        if appointments:
            reports = db.get_specific_from_table("SALON_REPORT", f"appointment_id = {safe_id}")
            for report in reports:
                reportlist.append(Report(report))
    elif current_user.get_user_type() in ["admin_appoint", "super_admin"]:
        [reportlist.append(Report(report)) for report in db.get_specific_from_table("SALON_REPORT", f"appointment_id = {safe_id}")]
    
    return render_template('editreports.html', reportlist=reportlist)

@Report_BP.route("/EditReport/<int:report_id>", methods=['GET','POST'])
@login_required
def EditReport(report_id):
    """Function that allows editing of a report"""
    safe_id = int(escape(report_id))

    if db.get_specific_from_table("salon_report", f"report_id = {safe_id}") == []:
        flash('Report not found.', 'error')
        if current_user.get_user_type() == 'client' or current_user.get_user_type() == 'professional':
            return redirect(url_for('Appointment_BP.my_appointments'))
        elif current_user.get_user_type() == 'admin_appoint' or current_user.get_user_type() == 'super_admin':
            return redirect(url_for('User_BP.admin_appointment'))
        else:
            return redirect(url_for('Appointment_BP.appointments'))
    else:
        report = Report(db.get_specific_from_table("salon_report", f"report_id = {safe_id}")[0])
    form = UpdateReportForm()

    if request.method == 'POST':
        if form.validate_on_submit():
            data = {
                "status" : form.status.data,
                "date_report" : form.date_report.data,
                "feedback_client" : form.client_feedback.data,
                "feedback_professional" : form.provider_feedback.data
            }
            db.update_specific_to_table("salon_report", data, f"report_id = {safe_id}")
            flash('Report updated successfully!','success')
            if current_user.get_user_type() == "super_admin" or current_user.get_user_type() == "admin_appoint":
                add_log(current_user.get_user_id(), "SALON_REPORT", "UPDATE", f"Updated report {safe_id}")
            return redirect(url_for('Report_BP.EditReports', appointment_id=report.get_appointment_id()))

    form.status.data = report.get_status()
    form.date_report.data = report.get_date_report()
    form.client_feedback.data = report.get_feedback_client()
    form.provider_feedback.data = report.get_feedback_professional()

    return render_template('editreport.html', form=form, report=report)