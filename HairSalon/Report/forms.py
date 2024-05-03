from flask_wtf import FlaskForm
from wtforms import SelectField, DateField, StringField, SubmitField
from wtforms.validators import DataRequired, Length

class AddReportForm(FlaskForm):
    """Class to add Report"""
    status = SelectField('Status', choices=[('inactive','Inactive'), ('closed','Closed'), ('done','Done'), ('grieve','Grieve'), ('complaint','Complaint')], validators=[DataRequired()])
    date_report = DateField('Report Date', validators=[DataRequired()])
    feedback = StringField('Feedback', validators=[Length(max=500)])
    submit = SubmitField('Add Report')

class ReplyReportForm(FlaskForm):
    """Class to add Report"""
    date_report = DateField('Report Date', validators=[DataRequired()])
    feedback = StringField('Feedback', validators=[Length(max=500)])
    submit = SubmitField('Reply')
