from flask_wtf import FlaskForm
from wtforms import SubmitField, RadioField

class FilterAppointmentForm(FlaskForm):
    """Class representing the Appointment Form"""
    filter = RadioField('Filter', choices=[("all", "All"),("Cancelled", "Cancelled"), ("Scheduled", "Scheduled"), ("Completed", "Completed")], default="all")
    sort = RadioField('Sort', choices=[("date_appoint DESC", "Date"), ("slot", "Slot"), ("consumer_name", "Client"), ("provider_name", "Professional")], default="date_appoint DESC")
    submit = SubmitField("Submit")

class Appointment(FlaskForm):
    