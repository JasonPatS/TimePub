import os
import sys

# FORCE APPLICATION TO USE XCB BACKEND FOR DISPLAY SERVER INTERACTION ON LINUX
if sys.platform == "linux":
    # MUST BE SET BEFORE "QApplication()" IS CALLED
    os.environ["QT_QPA_PLATFORM"] = "xcb"

from PyQt6.QtWidgets import QApplication

from src import main_window
from src import shared
from src import theme

# DISABLE OS'S AUTOMATIC HIGH-DPI SCALING SETTINGS
os.environ["QT_AUTO_SCREEN_SCALE_FACTOR"] = "0"

# FORCE APPLICATION TO RENDER AT 1.0X (100%) SCALE FACTOR
os.environ["QT_SCALE_FACTOR"] = "1"

# IF SCRIPT IS RUN DIRECTLY IN "main.py"
if __name__ == "__main__":

    # APPLICATION INSTANTIATION
    app = QApplication(sys.argv)

    # APPLICATION THEME SET
    app.setStyle("Fusion")
    app.setPalette(theme.main_palette())
    app.setStyleSheet(theme.universal_style_sheet)

    # MAIN WINDOW INSTANTIATION
    shared.main_window = main_window.MainWindowObj()

    # GENERATE AND SET ICON
    shared.main_window.setWindowIcon(shared.make_icon())

    # DISPLAY MAIN WINDOW MAXIMIZED
    shared.main_window.showMaximized()

    # EXECUTE APPLICATION AND IMMEDIATE TERMINATION UPON EXIT
    sys.exit(app.exec())
