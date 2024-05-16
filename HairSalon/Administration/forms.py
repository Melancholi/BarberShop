from flask_wtf import FlaskForm
from wtforms import SubmitField, RadioField

class FilterUserForm(FlaskForm):
    """Class representing the Form used to filter users in the admin_user view"""
    filter = RadioField('Filter', choices=[("all", "All"),("client", "Client"), ("professional", "Professional"), 
                                           ("admin_user", "Admin (Users)"), ("admin_appoint", "Admin (Appointments)")], 
                                           default="all")
    submit = SubmitField("Submit")