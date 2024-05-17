from flask_wtf import FlaskForm
from wtforms import SelectField, DateField, StringField, SubmitField
from wtforms.validators import DataRequired, Length
from datetime import datetime
class AddReportForm(FlaskForm):
    """Class to add Report"""
    status = SelectField('Status', choices=[('inactive','Inactive'), ('closed','Closed'), ('done','Done'), ('grieve','Grieve'), ('complaint','Complaint')], validators=[DataRequired()])
    date_report = DateField('Report Date', default=datetime.today(), validators=[DataRequired()])
    feedback = StringField('Feedback', validators=[Length(max=500)])
    submit = SubmitField('Add Report')

class ReplyReportForm(FlaskForm):
    """Class to add reply Report"""
    date_report = DateField('Report Date', default=datetime.today(),validators=[DataRequired()])
    feedback = StringField('Feedback', validators=[Length(max=500)])
    submit = SubmitField('Reply')
    
class UpdateReportForm(FlaskForm):
    """Class to update the report"""
    status =SelectField('Status', choices=[('inactive','Inactive'), ('closed','Closed'), ('done','Done'), ('grieve','Grieve'), ('complaint','Complaint')], validators=[DataRequired()])
    date_report = DateField('Report Date', default=datetime.today(), validators=[DataRequired()])
    client_feedback = StringField('Client Feedback', validators=[Length(max=500)])
    provider_feedback = StringField('Provider Feedback', validators=[Length(max=500)])
    submit = SubmitField('Add Report')