from flask_wtf import FlaskForm
from wtforms import SubmitField, RadioField

class FilterAppointmentForm(FlaskForm):
    """Class representing the Appointment Form"""
    
    submit = SubmitField("Submit")
