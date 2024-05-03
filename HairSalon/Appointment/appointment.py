from datetime import datetime
class Appointment:
    """Class representing a salon appointment"""
    def __init__(self, data):
        self.__appointment_id = data[0]
        self.__status = data[1]
        self.__approved = data[2]
        self.__date_appoint = data[3]
        self.__slot = data[4]
        self.__venue = data[5]
        self.__consumer_id = data[6]
        self.__provider_id = data[7]
        self.__consumer_name = data[8]
        self.__provider_name = data[9]
        self.__nber_services = data[10]
    
    def get_date_only(self):
        '''Returns the date part of the date and time given '''
        return str(self.__date_appoint).split(' ')[0]
    def get_appointment_id(self):
        """Function returning the appointment ID (getter method)"""
        return self.__appointment_id
    
    def get_status(self):
        """Function returning the status (getter method)"""
        return self.__status
    
    def get_approved(self):
        """Function returning the approved status (getter method)"""
        return self.__approved
    
    def get_date_appoint(self):
        """Function returning the appointment date (getter method)"""
        return self.__date_appoint
    
    def get_slot(self):
        """Function returning the slot (getter method)"""
        return self.__slot
    
    def get_venue(self):
        """Function returning the venue (getter method)"""
        return self.__venue
    
    def get_consumer_id(self):
        """Function returning the consumer ID (getter method)"""
        return self.__consumer_id
    
    def get_provider_id(self):
        """Function returning the provider ID (getter method)"""
        return self.__provider_id
    
    def get_consumer_name(self):
        """Function returning the consumer name (getter method)"""
        return self.__consumer_name
    
    def get_provider_name(self):
        """Function returning the provider name (getter method)"""
        return self.__provider_name
    
    def get_nber_services(self):
        """Function returning the number of services (getter method)"""
        return self.__nber_services
    
    def __str__(self):
        return f"Appointment ID: {self.__appointment_id}, Status: {self.__status}, Approved: {self.__approved}, Date: {self.get_date_only()}, Slot: {self.__slot}, Venue: {self.__venue}, Consumer ID: {self.__consumer_id}, Provider ID: {self.__provider_id}, Consumer Name: {self.__consumer_name}, Provider Name: {self.__provider_name}, Number of Services: {self.__nber_services}"
