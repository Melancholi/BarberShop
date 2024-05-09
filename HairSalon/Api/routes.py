from flask import Blueprint, render_template, jsonify, request
from flask_restful import Api, Resource
from HairSalon.OracleDB.database import db
from markupsafe import escape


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

api.add_resource(Appointments, '/api/appointments')
api.add_resource(Appointment, '/api/appointments/<appointment_id>')