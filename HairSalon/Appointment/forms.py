from flask_wtf import FlaskForm
from wtforms import SubmitField, RadioField, StringField,DateField,SelectField,IntegerField,HiddenField
from wtforms.validators import DataRequired, Length, EqualTo,Optional,NumberRange
from ..utilities import *
class FilterAppointmentForm(FlaskForm):
    """Class representing the Appointment Form"""
    filter = RadioField('Filter', choices=[("all", "All"),("Cancelled", "Cancelled"), ("Scheduled", "Scheduled"), ("Completed", "Completed")], default="all")
    sort = RadioField('Sort', choices=[("date_appoint DESC", "Date"), ("TO_NUMBER(SUBSTR(SLOT, 1, INSTR(SLOT, '-') - 1))", "Slot"), ("consumer_name", "Client"), ("provider_name", "Professional")], default="date_appoint DESC")
    submit = SubmitField("Submit")

class AppointmentForm(FlaskForm):
    """Class to add Appointment"""
    date_appoint = DateField('Appointment Date', validators=[DataRequired()])
    slot = SelectField('Slot', choices=make_slots(), validators=[DataRequired()])
    venue = SelectField('Venue', choices=[venue for venue in venues], validators=[DataRequired()])
    customer_name = SelectField('Customer Name',choices=[customer.get_user_name() for customer in get_all_customers()], validators=[Optional()])
    provider_name = SelectField('Provider Name',choices=[provider.get_user_name() for provider in get_all_providers()], validators=[Optional()])
    service_name= SelectField("Service Name",choices=[service for service in services],validators=[DataRequired()])
    service_price= IntegerField("Service Price",default=45,validators=[DataRequired(),NumberRange(min=0,max=100)])
    service_materials= StringField("Service Material",default="Clippers,Comb,Razor",validators=[DataRequired(),Length(min=1,max=100)])
    submit = SubmitField('Add Appointment')
        
class UpdateForm(FlaskForm):
    """Class to update Appointment"""
    appointment_id = StringField('Appointment ID')
    status = SelectField('Status', choices=[("Cancelled", "Cancelled"), ("Scheduled", "Scheduled"), ("Completed", "Completed")], validators=[Optional()])
    date_appoint = DateField('Appointment Date', validators=[Optional()])
    slot = SelectField('Slot', choices=make_slots(), validators=[Optional()])
    venue = SelectField('Venue', choices=[(venue) for venue in venues], validators=[Optional()])
    consumer_name = SelectField('Consumer Name',choices=[customer.get_user_name() for customer in get_all_customers()], validators=[Optional()])
    provider_name = SelectField('Provider Name',choices=[provider.get_user_name() for provider in get_all_providers()], validators=[DataRequired(), Length(min=1, max=100)])
    submit = SubmitField('Update Appointment')