import os
import secrets
from PIL import Image
from flask import current_app
from .OracleDB.database import db
from .Users.User import User

def save_file(form_file):
    random_file_name = secrets.token_hex(8)
    f_name, f_ext = os.path.splitext(form_file.filename)
    new_filename = random_file_name + f_ext
    new_file_path = os.path.join(current_app.root_path, "static/images/user-pics", new_filename)
    i=Image.open(form_file)

    image_new_size = (150,150)
    i.thumbnail(image_new_size)
    i.save(new_file_path)
    return new_filename


venues = {
    "room1":"room1",
    "room2":"room2",
    "room3":"room3",
}
services = [
    "basic hair cut",
    "Beard cut",
    "Hair and Beard cut",
    "hair coloring"
]

statuses = [
    "Completed",
    "Scheduled",
    "Cancelled"
]

def make_slots(start_hour=9,end_hour=17,slot_duration=1):
    slots= []
    current_hour = start_hour
    while current_hour < end_hour:
        slot_label = f"{current_hour}-{current_hour+slot_duration}"
        slots.append(slot_label)
        current_hour+=slot_duration
    return slots

def get_all_providers():
    providers_name = []
    data = db.get_specific_from_table("SALON_USER","User_Type='professional'")
    for provider in data:
        providers_name.append(provider[4])
    return providers_name

def get_all_customers():
    customers_name = []
    data = db.get_specific_from_table("SALON_USER","User_Type='client'")
    for customer in data:
        customers_name.append(customer[4])
    return customers_name

def add_log( admin_id, changed_table, action, description):
    '''Takes the necessary info and adds a log to the db'''
    data = {
        'AdminId': admin_id,
        'TableChanged': changed_table,
        'Action': action, 
        'Description': description
    }
    db.add_specific_to_table("LOG_TABLE", data)
                                    