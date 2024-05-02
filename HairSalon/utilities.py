from .OracleDB.database import Database
from .Users.User import User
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

def make_slots(start_hour=9,end_hour=17,slot_duration=1):
    slots= []
    current_hour = start_hour
    while current_hour < end_hour:
        slot_label = f"{current_hour}-{current_hour+slot_duration}"
        slots.append(slot_label)
        current_hour+=slot_duration
    return slots
def get_all_providers():
    db= Database()
    providers = []
    # import pdb
    # pdb.set_trace()
    data = db.get_specific_from_table("SALON_CLIENT","User_Type='professional'")
    for provider in data:
        providers.append(User(provider[4]))
    return providers