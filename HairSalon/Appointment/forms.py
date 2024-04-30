from flask_wtf import FlaskForm
from wtforms import SubmitField, RadioField, StringField,DateField,SelectField
from wtforms.validators import DataRequired, Length, EqualTo
from ..utilities import *
class FilterAppointmentForm(FlaskForm):
    """Class representing the Appointment Form"""
    filter = RadioField('Filter', choices=[("all", "All"),("Cancelled", "Cancelled"), ("Scheduled", "Scheduled"), ("Completed", "Completed")], default="all")
    sort = RadioField('Sort', choices=[("date_appoint DESC", "Date"), ("slot", "Slot"), ("consumer_name", "Client"), ("provider_name", "Professional")], default="date_appoint DESC")
    submit = SubmitField("Submit")

class AppointmentForm(FlaskForm):
    """Class to add Appointment"""
    status = SelectField('Status', choices=[('cancelled','Cancelled'), ('scheduled','Scheduled'),('completed','Completed')], validators=[DataRequired()])
    date_appoint = DateField('Appointment Date', validators=[DataRequired()])
    slot = SelectField('Slot', choices=make_slots(), validators=[DataRequired()])
    venue = SelectField('Venue', choices=[venue for venue in venues], validators=[DataRequired()])
    consumer_name = StringField('Consumer Name', validators=[DataRequired(), Length(min=1, max=100)])
    provider_name = StringField('Provider Name', validators=[DataRequired(), Length(min=1, max=100)])
    submit = SubmitField('Add Appointment')
    