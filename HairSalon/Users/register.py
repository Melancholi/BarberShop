class Register:
    """Class representing a salon client"""
    def __init__(self, data):
        self.__user_id = data[0]
        self.__is_active = data[1]
        self.__user_type = data[2]
        self.__access_level = data[3]
        self.__user_name = data[4]
        self.__email = data[5]
        self.__user_image = data[6]
        self.__password = data[7]
        self.__phone_number = data[8]
        self.__address = data[9]
        self.__age = data[10]
        self.__pay_rate = data[11]
        self.__specialty = data[12]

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

    def __str__(self):
        return f"User ID: {self.__user_id}, IsActive: {self.__is_active}, UserType: {self.__user_type}, AccessLevel: {self.__access_level}, UserName: {self.__user_name}, Email: {self.__email}, UserImage: {self.__user_image}, Password: {self.__password}, PhoneNumber: {self.__phone_number}, Address: {self.__address}, Age: {self.__age}, PayRate: {self.__pay_rate}, Specialty: {self.__specialty}"
