import os
import secrets
from PIL import Image
from flask import current_app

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
services = {
    "basic hair cut":[45,1,"basic hair cut with no extra service"],
    "Beard cut":[30,1,"Basic beard cut"],
    "Hair and Beard cut":[70,1,"beard and hair cut"],
    "hair coloring":[40,1,"Hair coloring with color of your choice"]
}

def make_slots(start_hour=9,end_hour=17,slot_duration=1):
    slots= []
    current_hour = start_hour
    while current_hour < end_hour:
        slot_label = f"{current_hour}-{current_hour+slot_duration}"
        slots.append(slot_label)
        current_hour+=slot_duration
    return slots