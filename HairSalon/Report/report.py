class Report:
    """Class representing a salon report"""
    def __init__(self, data):
        self.__report_id = data[0]
        self.__appointment_id = data[1]
        self.__status = data[2]
        self.__date_report = data[3]
        self.__feedback_professional = data[4]
        self.__feedback_client = data[5]
    
    def get_report_id(self):
        """Function returning the report ID (getter method)"""
        return self.__report_id
    
    def get_appointment_id(self):
        """Function returning the appointment ID (getter method)"""
        return self.__appointment_id
    
    def get_status(self):
        """Function returning the status (getter method)"""
        return self.__status
    
    def get_date_report(self):
        """Function returning the report date (getter method)"""
        return self.__date_report
    
    def get_feedback_professional(self):
        """Function returning the professional feedback (getter method)"""
        return self.__feedback_professional
    
    def get_feedback_client(self):
        """Function returning the client feedback (getter method)"""
        return self.__feedback_client
    
    def __str__(self):
        return f"Report ID: {self.__report_id}, Appointment ID: {self.__appointment_id}, Status: {self.__status}, Date: {self.__date_report}, Professional Feedback: {self.__feedback_professional}, Client Feedback: {self.__feedback_client}"
