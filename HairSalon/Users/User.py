from flask_login import UserMixin
from HairSalon.OracleDB.database import Database
db = Database()

class User(UserMixin):
    """Class representing an Author"""
    def __init__(self, username):
        user = db.get_specific_from_table("SALON_USER",f"USER_NAME='{username}'" )
        self.__user_id = user[0][0]
        self.__is_active = user[0][1]
        self.__user_type = user[0][2]
        self.__access_level = user[0][3]
        self.__user_name = user[0][4]
        self.__email = user[0][5]
        self.__user_image = user[0][6]
        self.__password = user[0][7]
        self.__phone_number = user[0][8]
        self.__address = user[0][9]
        self.__age = user[0][10]
        self.__pay_rate = user[0][11]
        self.__specialty = user[0][12]
        self.__warning_level = user[0][13]

    #getter methods for each attribute
    def get_user_id(self):
        return self.__user_id
    
    def get_is_active(self):
        return self.__is_active
    
    def get_user_type(self):
        return self.__user_type
    
    def get_access_level(self):
        return self.__access_level
    
    def get_user_name(self):
        return self.__user_name
    
    def get_email(self):
        return self.__email
    
    def get_user_image(self):
        return self.__user_image
    
    def get_password(self):
        return self.__password
    
    def get_phone_number(self):
        return self.__phone_number
    
    def get_address(self):
        return self.__address
    
    def get_age(self):
        return self.__age
    
    def get_pay_rate(self):
        return self.__pay_rate
    
    def get_specialty(self):
        return self.__specialty
    
    def is_authenticated(self):
        return True 
     
    def is_active(self):
        return True 

    def is_anonymous(self):
        return False
    
    def get_id(self):
        return str(self.__user_name)
    def get_warning_level(self):
        return self.__warning_level

    def __str__(self):
        return f"User ID: {self.__user_id}, IsActive: {self.__is_active}, UserType: {self.__user_type}, AccessLevel: {self.__access_level}, UserName: {self.__user_name}, Email: {self.__email}, UserImage: {self.__user_image}, Password: {self.__password}, PhoneNumber: {self.__phone_number}, Address: {self.__address}, Age: {self.__age}, PayRate: {self.__pay_rate}, Specialty: {self.__specialty}"
