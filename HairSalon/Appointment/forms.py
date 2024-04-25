from flask_wtf import FlaskForm
from wtforms import SubmitField, RadioField

class FilterAppointmentForm(FlaskForm):
    """Class representing the Appointment Form"""
    filter = RadioField('Filter', choices=[("all", "All"),("cancelled", "Cancelled"), ("pending", "Pending"), ("completed", "Completed")], default="all")
    sort = RadioField('Sort', choices=[("date_appoint DESC", "Date"), ("slot", "Slot"), ("consumer_name", "Client"), ("provider_name", "Professional")], default="date")
    submit = SubmitField("Submit")
