from PyQt6.QtGui import QColor, QPalette


# SET COLOR
def set_palette_color(arg1, arg2, arg3):
    return QColor(arg1, arg2, arg3)


def set_sheet_color(arg1, arg2, arg3):
    return f"rgb({arg1}, {arg2}, {arg3})"


# FONT
font_family = "Yu Gothic UI"

# COLORS
dic_colors = {
    "Black": (0, 0, 0),
    "Dark Gray-Green": (50, 60, 57),
    "Dark Olive Green": (75, 105, 47),
    "Dark Teal": (55, 148, 110),
    "White": (255, 255, 255),
}

# STYLE SHEETS
universal_style_sheet = f"""
    * {{
        font-family : {font_family};
    }}
    QMenuBar {{
        background-color: {set_sheet_color(*dic_colors["Dark Gray-Green"])};
    }}
    QMenuBar::item {{
        background: transparent;
        color: {set_sheet_color(*dic_colors["White"])};
    }}
    QMenuBar::item:selected {{
        background-color: {set_sheet_color(*dic_colors["Dark Teal"])};
        color: {set_sheet_color(*dic_colors["White"])};
    }}
    QMenuBar::item:open {{
        background-color: {set_sheet_color(*dic_colors["Dark Teal"])};
        color: {set_sheet_color(*dic_colors["White"])};
    }}
    QMenu {{
        background-color: {set_sheet_color(*dic_colors["Dark Gray-Green"])};
    }}
    QMenu::item {{
        background: transparent;
        color: {set_sheet_color(*dic_colors["White"])};
    }}
    QMenu::item:selected {{
        background-color:  {set_sheet_color(*dic_colors["Dark Teal"])};
        color: {set_sheet_color(*dic_colors["White"])};
    }}
"""

lbl_day_style_sheet = f"""
    QLabel {{
        background-color: {set_sheet_color(*dic_colors["White"])};
        border-color: {set_sheet_color(*dic_colors["Black"])};
        border-width: 2px;
        color: {set_sheet_color(*dic_colors["Black"])};
        font-weight: bold;
        padding: 4px;
    }}
"""


# PALETTE
def main_palette():

    # PALETTE INSTANTIATION
    palette = QPalette()

    # BACKGROUND COLOR FOR WINDOWS
    palette.setColor(
        QPalette.ColorRole.Window, set_palette_color(*dic_colors["Dark Gray-Green"])
    )

    # COLOR FOR TEXT DRAWN ON WINDOW BACKGROUNDS
    palette.setColor(
        QPalette.ColorRole.WindowText, set_palette_color(*dic_colors["White"])
    )

    # BACKGROUND COLOR FOR WIDGETS THAT DISPLAY TEXTS
    palette.setColor(
        QPalette.ColorRole.Base, set_palette_color(*dic_colors["Dark Olive Green"])
    )

    # COLOR FOR TEXT WITHIN WIDGETS
    palette.setColor(QPalette.ColorRole.Text, set_palette_color(*dic_colors["White"]))

    # COLOR FOR BUTTONS
    palette.setColor(
        QPalette.ColorRole.Button, set_palette_color(*dic_colors["Dark Gray-Green"])
    )

    # COLOR FOR TEXT WITHIN BUTTONS
    palette.setColor(
        QPalette.ColorRole.ButtonText, set_palette_color(*dic_colors["White"])
    )

    # COLOR OF HIGHLIGHT
    palette.setColor(
        QPalette.ColorRole.Highlight, set_palette_color(*dic_colors["Dark Teal"])
    )

    # COLOR OF HIGHLIGHTED TEXTS
    palette.setColor(
        QPalette.ColorRole.HighlightedText, set_palette_color(*dic_colors["White"])
    )

    return palette
