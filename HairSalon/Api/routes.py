import datetime
from flask import Blueprint, render_template, jsonify, request
from flask_restful import Api, Resource
from HairSalon.OracleDB.database import db
from markupsafe import escape
from HairSalon.utilities import make_slots, venues, statuses


Api_BP  = Blueprint('api', __name__)
api = Api(Api_BP)

class Appointments(Resource):
    def get(self):
        appointment_list = db.get_all_from_table("SALON_APPOINTMENT")
        return jsonify(({"len":len(appointment_list), "appointment_list":appointment_list}))

class Appointment(Resource):
    def get(self, appointment_id):
        safe_id = escape(appointment_id)
        try:
            specific_appointment =  db.get_specific_from_table("SALON_APPOINTMENT",f"appointment_id={safe_id}")[0]
        except:
            return  f'Appointment {safe_id} not found', 404
        return jsonify(specific_appointment)
    def delete(self, appointment_id):
        safe_id = escape(appointment_id)
        try:
            specific_appointment =  db.get_specific_from_table("SALON_APPOINTMENT",f"appointment_id={safe_id}")[0]
        except:
            return  f'Appointment {safe_id} not found', 404
        db.delete_specific_from_table("SALON_APPOINTMENT", f"appointment_id={safe_id}")
        return f'Appointment {safe_id} has been deleted', 204
    def put(self, appointment_id):
        safe_id = escape(appointment_id)
        data = request.json
        # Check that the specified id exists in the db
        try:
            existing_appointment =  db.get_specific_from_table("SALON_APPOINTMENT",f"appointment_id={safe_id}")[0]
        except:
            return  f'Appointment {safe_id} not found', 404
        # Check that the date is provided in the appropriate format
        try:
            date_list = data['DATE_APPOINT'].split('-')
            year = int(date_list[0])
            month = int(date_list[1])
            day = int(date_list[2])
            formatted_date = datetime.datetime(year, month, day)
        except: 
            return "Invalid date! Please provide the date in the format 'YYYY-MM-DD'", 400
        error_message = validate_data(data)
        if error_message:
            return error_message, 400
        update_data = {
            "STATUS": data['STATUS'],
            "DATE_APPOINT": formatted_date,
            "SLOT": data['SLOT'],
            "VENUE": data['VENUE'],
        }
        db.update_specific_to_table('SALON_APPOINTMENT', update_data, f"APPOINTMENT_ID={safe_id}")
        return self.get(safe_id)
    
def validate_data(data):
        if data['SLOT'] not in make_slots():
            return "The specified slot is unavailable"
        if data['VENUE'] not in venues:
            return "The specified venue doesn't exist"
        if data['STATUS'] not in statuses:
            return "Please choose an acceptable status, either Completed, Scheduled, or Cancelled"

api.add_resource(Appointments, '/api/appointments')
api.add_resource(Appointment, '/api/appointments/<appointment_id>')