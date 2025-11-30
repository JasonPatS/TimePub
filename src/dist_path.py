import os
import sys

from pathlib import Path

from . import dist_path


def get_root_path():

    # IF CODE IS RUN AT "pyinstaller" (.exe)
    if getattr(sys, "frozen", False):

        # RETURN PATH OF "app_name.exe"
        return os.path.dirname(sys.executable)

    # IF CODE IS RUN AT VS CODE
    else:
        # folder_app\folder_resources\file.py -> folder_app\folder_resources
        base_path = os.path.dirname(os.path.abspath(__file__))

        # folder_app\folder_resources -> folder_app
        return os.path.dirname(base_path)


def get_resource_path(*relative_path):

    # "sys._MEIPASS" STORES ABSOLUTE PATH TO "_MEIPASS" FOLDER
    # IT IS LOCATED IN C:\Users\name\AppData\Local\Temp
    # "_MEIPASS" IS GENERATED EVERY TIME ".exe" FILE IS RUN
    # IT WILL BEGONE WHEN ".exe" FILE STOP RUNNING
    # "_MEIPASS" STORES ALL THE BUNDLED FILES AND APPLICATION DEPENDENCIES
    # ".exe" FILE WILL THEN TAKE THE DATA FROM "_MEIPASS" EVERY TIME IT IS NEEDED IN THE CODE

    # IF CODE IS RUN AT "pyinstaller" (.exe)
    # RETURN _MEIPASS\relative_path
    if getattr(sys, "frozen", False):
        base_path = sys._MEIPASS

    # IF CODE IS RUN AT VS CODE
    # RETURN folder_app\relative_path
    else:
        base_path = dist_path.get_root_path()

    # RETURN PATH OBJECT (NEEDS TO BE CONVERTED TO STRING IN SOME CASES)
    return Path(base_path, *relative_path)
