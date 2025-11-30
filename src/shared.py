import sys

from PyQt6.QtGui import QIcon

from . import dist_path

# SHARED DATA INITIALIZATION
main_window = None

menu0 = None
act_mn0A = None
act_mn0B = None
act_mn0C = None
act_mn0D = None

menu1 = None
act_mn1A = None
act_mn1B = None

lbl_day1 = None
lbl_day2 = None
lbl_day3 = None
lbl_day4 = None
lbl_day5 = None
lbl_day6 = None
lbl_day7 = None

lay_day1 = None
lay_day2 = None
lay_day3 = None
lay_day4 = None
lay_day5 = None
lay_day6 = None
lay_day7 = None

sliced_dic_menu = None
sliced_dic_lay = None

current_path = None

# MENU DICTIONARY
dic_menu = {
    "mn_file": menu0,
    "f_new": act_mn0A,
    "f_open": act_mn0B,
    "f_save": act_mn0C,
    "f_save_as": act_mn0D,
    "mn_language": menu1,
    "l_en": act_mn1A,
    "l_ja": act_mn1B,
    "d_mon": lbl_day1,
    "d_tues": lbl_day2,
    "d_wed": lbl_day3,
    "d_thurs": lbl_day4,
    "d_fri": lbl_day5,
    "d_sat": lbl_day6,
    "d_sun": lbl_day7,
    "lay_day1": lay_day1,
    "lay_day2": lay_day2,
    "lay_day3": lay_day3,
    "lay_day4": lay_day4,
    "lay_day5": lay_day5,
    "lay_day6": lay_day6,
    "lay_day7": lay_day7,
}

# DAY SELECTION DICTIONARY
key_sel_day = ["d_mon", "d_tues", "d_wed", "d_thurs", "d_fri", "d_sat", "d_sun"]

# CATEGORY SELECTION DICTIONARY
key_sel_cat = [
    "cat_work",
    "cat_study",
    "cat_rest",
    "cat_hobby",
    "cat_trans",
    "cat_other",
]

# SAVE/LOAD DATA DICTIONARY
dic_save_load = {
    "d_mon": [],
    "d_tues": [],
    "d_wed": [],
    "d_thurs": [],
    "d_fri": [],
    "d_sat": [],
    "d_sun": [],
}


# UPDATE MENU DICTIONARY
def update_dic_menu(key_arg, value_arg):
    dic_menu[key_arg] = value_arg


# GENERATE ICON BASED ON OS
def make_icon():
    if sys.platform.startswith("win"):
        app_icon = "TimePubIcon.ico"
    elif sys.platform.startswith("darwin"):
        app_icon = "TimePubIcon.icns"
    else:
        app_icon = "TimePubIcon_512x512.png"

    # PATH OBJECT NEEDS TO BE CONVERTED INTO STRING FOR "QIcon"
    return QIcon(str(dist_path.get_resource_path("assets", "icons", app_icon)))
