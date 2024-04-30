from flask_wtf import FlaskForm
from wtforms import SelectField, StringField, SubmitField, IntegerField, FloatField, PasswordField
from wtforms.validators import DataRequired, Length, Email, NumberRange, Optional
import email_validator
class RegisterForm(FlaskForm):
    """Class representing the Register Form"""
    user_type = SelectField("User_Type", choices=[('client', 'Client'), ('professional', 'Professional')])
    is_active = IntegerField("Is_Active", validators=[DataRequired(), NumberRange(min=0, max=1)])
    access_level = IntegerField("Access_Level", validators=[DataRequired(), NumberRange(min=1, max=3)])
    user_name = StringField("User_Name", validators=[DataRequired(), Length(max=15)])
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=120)])
    user_image = StringField("User_Image", validators=[Optional(),Length(max=30)])
    password = StringField("Password", validators=[DataRequired(), Length(max=80)])
    phone_number = StringField("Phone_Number", validators=[Optional(),Length(max=15)])
    address = StringField("Address", validators=[DataRequired(), Length(max=15)])
    age = IntegerField("Age", validators=[Optional(),NumberRange(min=0, max=150)])
    pay_rate = FloatField("Pay_Rate", validators=[Optional(),NumberRange(min=0, max=99999.99)])  
    specialty = StringField("Specialty", validators=[Optional(),Length(max=15)])
    submit = SubmitField("Register")


class LoginForm(FlaskForm):
    """Class representing the Register Form"""
    user_name = StringField("User_Name", validators=[DataRequired(), Length(max=15)])
    password = PasswordField("Password", validators=[DataRequired(), Length(max=80)])
    submit = SubmitField("Login")