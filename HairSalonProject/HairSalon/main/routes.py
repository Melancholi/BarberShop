from HairSalon import *
from HairSalon import Blueprint

Main_BP = Blueprint("main",__name__,url_prefix="/",template_folder="templates")


@Main_BP.route("/")
def home():
    
    return render_template("home.html")