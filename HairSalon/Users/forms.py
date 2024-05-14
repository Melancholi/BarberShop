from flask_wtf import FlaskForm
from wtforms import SelectField, StringField, SubmitField, IntegerField, FloatField, PasswordField,BooleanField
from wtforms.validators import DataRequired, Length, Email, NumberRange, Optional,EqualTo
from flask_wtf.file import FileField, FileAllowed
import email_validator
class RegisterForm(FlaskForm):
    """Class representing the Register Form"""
    user_type = SelectField("user_type", choices=[('client', 'Client'), ('professional', 'Professional')])
    user_name = StringField("User_Name", validators=[DataRequired(), Length(max=15)])
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=120)])
    password = PasswordField("Password", validators=[DataRequired(), Length(max=80)])
    confirm_password = PasswordField("Confirm_Password", validators=[DataRequired(),EqualTo("password")])
    phone_number = StringField("Phone_Number", validators=[Optional(),Length(max=15)])
    address = StringField("Address", validators=[DataRequired(), Length(max=15)])
    age = IntegerField("Age", validators=[Optional(),NumberRange(min=0, max=150)])
    pay_rate = FloatField("Pay_Rate", validators=[Optional(),NumberRange(min=0, max=99999.99)])  
    specialty = StringField("Specialty", validators=[Optional(),Length(max=15)])
    submit = SubmitField("Register")

class AdminRegisterForm(FlaskForm):
    """Class representing the Register Form"""
    user_type = SelectField("user_type", choices=[('client', 'Client'), ('professional', 'Professional'), 
                                                  ('admin_appoint', 'Admin (Appointment)'), ('admin_user', 'Admin (User)')])
    user_name = StringField("User_Name", validators=[DataRequired(), Length(max=15)])
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=120)])
    password = PasswordField("Password", validators=[DataRequired(), Length(max=80)])
    confirm_password = PasswordField("Confirm_Password", validators=[DataRequired(),EqualTo("password")])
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


class EditForm(FlaskForm):
    """Class representing the Register Form"""
    user_name = StringField("User_Name", validators=[DataRequired(), Length(max=15)])
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=120)])
    phone_number = StringField("Phone_Number", validators=[Optional(),Length(max=15)])
    address = StringField("Address", validators=[DataRequired(), Length(max=15)])
    age = IntegerField("Age", validators=[Optional(),NumberRange(min=0, max=150)])
    profile_image = FileField("Profile_Image", validators=[Optional(), FileAllowed(['jpg', 'jpeg', 'png', 'gif'])])
    submit = SubmitField("Confirm Edit")

class UpdatePasswordForm(FlaskForm):
    """Class representing the Register Form"""
    password = PasswordField("Current_Password", validators=[Length(max=80)])
    new_password = PasswordField("New_Password", validators=[DataRequired(), Length(max=80)])
    confirm_new_password = PasswordField("Confirm_New_Password", validators=[DataRequired(),EqualTo("new_password")])
    submit = SubmitField("Update Password")