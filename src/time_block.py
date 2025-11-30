from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QLabel

from . import shared
from . import theme
from . import translator


class TimeBlock(QLabel):

    def __init__(
        self,
        index_list_day,
        index_list_cat,
        hour_from,
        minute_from,
        hour_to,
        minute_to,
        desc,
    ):
        super().__init__()

        # 1. INITIALIZATION
        self.key_category = shared.key_sel_cat[index_list_cat - 1]
        self.hour_from = hour_from
        self.minute_from = minute_from
        self.hour_to = hour_to
        self.minute_to = minute_to
        self.time_duration_from = int(self.hour_from) * 60 + int(self.minute_from)
        self.time_duration_to = int(self.hour_to) * 60 + int(self.minute_to)
        self.duration = self.time_duration_to - self.time_duration_from
        self.desc = desc

        # 2. STORED INDEX FOR mousePressEvent()
        self.index_list_day = index_list_day
        self.index_list_cat = index_list_cat

        # 3. ALLOW TEXT WRAP
        self.setWordWrap(True)

        scan_start = 0
        if len(self.desc) > 10:
            while scan_start + 10 < len(self.desc):
                try:
                    self.desc.index(" ", scan_start, scan_start + 11)
                    scan_start = self.desc.index(" ", scan_start, scan_start + 11) + 1
                except Exception:
                    self.desc = (
                        self.desc[0 : scan_start + 10]
                        + "\u200b"
                        + self.desc[scan_start + 10 :]
                    )
                    scan_start = scan_start + 11

        # 4. SET STYLE SHEET
        self.setStyleSheet(theme.lbl_day_style_sheet)

        # 5. UPDATE TEXT
        self.update_txt()

    # UPDATE TEXT
    def update_txt(self):
        self.setText(
            f"{translator.main_trans.json_i18n_dic[self.key_category]} "
            f"({self.hour_from}:{self.minute_from} - {self.hour_to}:{self.minute_to})"
            f"<br><br>{self.desc}"
        )
        self.setAlignment(Qt.AlignmentFlag.AlignJustify | Qt.AlignmentFlag.AlignTop)

    # GETTER FUNCTIONS
    def get_duration_from(self):
        return self.time_duration_from

    def get_duration_to(self):
        return self.time_duration_to

    def get_index_list_day(self):
        return self.index_list_day

    def get_index_list_cat(self):
        return self.index_list_cat

    def get_hour_from(self):
        return self.hour_from

    def get_minute_from(self):
        return self.minute_from

    def get_hour_to(self):
        return self.hour_to

    def get_minute_to(self):
        return self.minute_to

    def get_desc(self):
        return self.desc

    def get_duration(self):
        return self.duration

    # GENERATE EDIT/DEL WINDOW UPON BEING CLICKED
    def mousePressEvent(self, a0):
        shared.main_window.edit_del_time_block(
            self,
            self.index_list_day,
            self.index_list_cat,
            self.hour_from,
            self.minute_from,
            self.hour_to,
            self.minute_to,
            self.desc,
        )
