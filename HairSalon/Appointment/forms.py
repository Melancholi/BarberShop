from flask_wtf import FlaskForm
from wtforms import SubmitField, RadioField

class AppointmentForm(FlaskForm):
    """Class representing the Appointment Form"""
    status = RadioField("Status", choices=[('all', 'All'), ('cancelled', 'Cancelled'), ('pending', 'Pending'), ('consumed', 'Consumed')], default='all')
    date = RadioField("Date", choices=[('slot', 'Slot'), ('professional', 'Professional'), ('client', 'Client')], default='slot')
    submit = SubmitField("Submit")
