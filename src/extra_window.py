from PyQt6.QtCore import QTimer, Qt
from PyQt6.QtWidgets import (
    QComboBox,
    QDialog,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QScrollArea,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from . import shared
from . import time_block
from . import translator


class SpinBoxCust(QSpinBox):

    def textFromValue(self, v):
        return f"{v:02d}"


class ExtraWindowBase(QDialog):

    def __init__(self, key_day):
        super().__init__()

        # 1. GENERATE AND SET ICON
        self.setWindowIcon(shared.make_icon())

        # 2. LAYOUT (MAIN1)
        lay_main1 = QVBoxLayout()
        self.setLayout(lay_main1)

        # 3. LAYOUT (MAIN2)
        self.lay_main2 = QVBoxLayout()
        self.lay_main2.setAlignment(Qt.AlignmentFlag.AlignTop)

        # 4. WIDGET & SCROLL (MAIN2)
        main_widget = QWidget()
        main_widget.setLayout(self.lay_main2)

        main_scroll = QScrollArea()
        main_scroll.setWidget(main_widget)
        main_scroll.setWidgetResizable(True)
        lay_main1.addWidget(main_scroll)

        # 5. DAY SELECTION
        lbl_sel_day = QLabel(translator.main_trans.json_i18n_dic["sel_day"])

        self.list_day = QComboBox()
        self.list_day.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.list_day.addItems(
            [
                "",
                translator.main_trans.json_i18n_dic["d_mon"],
                translator.main_trans.json_i18n_dic["d_tues"],
                translator.main_trans.json_i18n_dic["d_wed"],
                translator.main_trans.json_i18n_dic["d_thurs"],
                translator.main_trans.json_i18n_dic["d_fri"],
                translator.main_trans.json_i18n_dic["d_sat"],
                translator.main_trans.json_i18n_dic["d_sun"],
            ]
        )

        for i, x in enumerate(shared.key_sel_day):
            if x == key_day:
                self.list_day.setCurrentIndex(i + 1)

        arr_sel_day = [lbl_sel_day, self.list_day]
        for x in arr_sel_day:
            self.lay_main2.addWidget(x)

        # 6. TIME SELECTION
        lbl_sel_time = QLabel(translator.main_trans.json_i18n_dic["sel_time_inter"])
        self.lay_main2.addWidget(lbl_sel_time)

        lay_sel_time = QHBoxLayout()
        self.lay_main2.addLayout(lay_sel_time)

        self.spin_hour_from = SpinBoxCust()
        self.spin_hour_to = SpinBoxCust()
        self.spin_minute_from = SpinBoxCust()
        self.spin_minute_to = SpinBoxCust()

        arr_sel_time = [
            [self.spin_hour_from, 23],
            [self.spin_minute_from, 59],
            [self.spin_hour_to, 23],
            [self.spin_minute_to, 59],
        ]
        for x in arr_sel_time:
            x[0].setRange(0, x[1])
            lay_sel_time.addWidget(x[0], 1)
        lay_sel_time.insertWidget(2, QLabel("-"))

        # 7. CATEGORY SELECTION
        lbl_sel_cat = QLabel(translator.main_trans.json_i18n_dic["sel_cat"])

        self.list_category = QComboBox()
        self.list_category.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.list_category.addItems(
            [
                "",
                translator.main_trans.json_i18n_dic["cat_work"],
                translator.main_trans.json_i18n_dic["cat_study"],
                translator.main_trans.json_i18n_dic["cat_rest"],
                translator.main_trans.json_i18n_dic["cat_hobby"],
                translator.main_trans.json_i18n_dic["cat_trans"],
                translator.main_trans.json_i18n_dic["cat_other"],
            ]
        )

        arr_sel_cat = [lbl_sel_cat, self.list_category]
        for x in arr_sel_cat:
            self.lay_main2.addWidget(x)

        # 8. DESCRIPTION
        lbl_desc = QLabel(translator.main_trans.json_i18n_dic["desc"])

        self.ledit_desc = QLineEdit()
        self.ledit_desc.setAttribute(Qt.WidgetAttribute.WA_InputMethodEnabled, True)
        self.ledit_desc.setPlaceholderText(
            translator.main_trans.json_i18n_dic["desc_pldr"]
        )

        arr_desc = [lbl_desc, self.ledit_desc]
        for x in arr_desc:
            self.lay_main2.addWidget(x)

        # 9. ADD/EDIT BUTTON
        self.btn_add_edit = QPushButton()
        self.btn_add_edit.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.lay_main2.addWidget(self.btn_add_edit)
        self.btn_add_edit.clicked.connect(self.check_info)

        # 10. ERROR LABEL
        self.lay_main2.addStretch()
        self.lbl_error = QLabel("")
        self.lay_main2.addWidget(self.lbl_error)

        # 11. TIMER
        self.timer = QTimer(self)
        self.timer.setTimerType(Qt.TimerType.CoarseTimer)

        # 12. SELECTED LAYOUT FOR TIME BLOCK INSERTION
        self.selected_layout = None

        # 13. INDEX TO PUT TIME BLOCK (DEFAULT = 1)
        self.index = 1

    def check_time(self):

        # 1. WRITTEN DURATION (FROM AND TO)
        time_duration_from = int(self.spin_hour_from.text()) * 60 + int(
            self.spin_minute_from.text()
        )
        time_duration_to = int(self.spin_hour_to.text()) * 60 + int(
            self.spin_minute_to.text()
        )

        # 2. SELECTED LAYOUT (MONDAY-SUNDAY)
        self.selected_layout = shared.sliced_dic_lay[self.list_day.currentIndex() - 1]

        # 3. RESULT
        rslt = False

        # 4. CHECK IF WRITTEN DURATION IS AT LEAST 1 MINUTE LONG
        if time_duration_from < time_duration_to:
            rslt = True

        # 5. IF LAYOUT IS ALREADY FILLED WITH AT LEAST 1 TIME BLOCK
        if self.selected_layout.count() > 1:

            # CHECK IF TIME BLOCK BELONGS AT THE START OF LAYOUT
            # (INDEX 0 = lbl_dayn)
            layout_obj_front = self.selected_layout.itemAt(1).widget()
            if time_duration_to <= layout_obj_front.get_duration_from():
                self.index = 1
                return rslt & True

            # CHECK IF TIME BLOCK BELONGS AT THE END OF LAYOUT
            # (INDEX 0 = lbl_dayn)
            layout_obj_back = self.selected_layout.itemAt(
                self.selected_layout.count() - 1
            ).widget()
            if time_duration_from >= layout_obj_back.get_duration_to():
                self.index = self.selected_layout.count()
                return rslt & True

            # CHECK IF TIME BLOCK BELONGS AT THE MIDDLE OF LAYOUT
            # (COUNTING FROM LEFT AND INDEX 0 = lbl_dayn)
            for i in range(1, self.selected_layout.count()):
                layout_obj_front = self.selected_layout.itemAt(i).widget()
                if time_duration_from >= layout_obj_front.get_duration_to():
                    layout_obj_back = self.selected_layout.itemAt(i + 1).widget()
                    if time_duration_to <= layout_obj_back.get_duration_from():
                        self.index = i + 1
                        return rslt & True

            # IF WRITTEN TIME INTERVAL INTERFERES WITH OTHER ACTIVITY TIME INTERVALS
            return False

        # IF LAYOUT DOES NOT CONTAIN ANY TIME BLOCK YET
        return rslt

    def make_time_block(self):

        # 1. IF DESCRIPTION IS EMPTY
        if self.ledit_desc.text() == "":
            self.ledit_desc.setText("-")

        # 2. TIME BLOCK INSTANTIATION
        timeblock = time_block.TimeBlock(
            self.list_day.currentIndex(),
            self.list_category.currentIndex(),
            self.spin_hour_from.text(),
            self.spin_minute_from.text(),
            self.spin_hour_to.text(),
            self.spin_minute_to.text(),
            self.ledit_desc.text(),
        )

        # 3. INSERT TIME BLOCK WITH IT'S INDEX (POSITION) AND DURATION (STRETCH)
        self.selected_layout.insertWidget(self.index, timeblock, timeblock.duration)

    def clear_error(self):
        self.lbl_error.clear()

    def check_info(self):

        # CHECK IF DAY AND CATEGORY ARE SELECTED
        # ALSO CHECK IF TIME INTERVAL IS CORRECT
        if (
            self.list_day.currentIndex() != 0
            and self.list_category.currentIndex() != 0
            and self.check_time()
        ):

            # GENERATE TIME BLOCK
            self.make_time_block()

            # CLOSE AND DELETE EXTRA WINDOW
            self.close()
            self.deleteLater()
        else:

            # DISPLAY ERROR
            self.lbl_error.setText(translator.main_trans.json_i18n_dic["error"])
            self.lbl_error.setWordWrap(True)

            # START 5-SECOND TIMER TO DELAY ERROR CLEARANCE
            self.timer.start(5000)
            self.timer.timeout.connect(lambda: self.clear_error())


class AddWindow(ExtraWindowBase):

    def __init__(self, key_day):
        super().__init__(key_day)

        # 1. TITLE
        self.setWindowTitle(translator.main_trans.json_i18n_dic["ttl_add"])

        # 2. ADD BUTTON
        self.btn_add_edit.setText(translator.main_trans.json_i18n_dic["btn_add"])


class EditDelWindow(ExtraWindowBase):

    def __init__(
        self,
        time_block,
        index_list_day,
        index_list_cat,
        hour_from,
        minute_from,
        hour_to,
        minute_to,
        desc,
    ):
        super().__init__(key_day=None)

        # 1 . TITLE
        self.setWindowTitle(translator.main_trans.json_i18n_dic["ttl_edit_del"])

        # 2. EDIT/DEL BUTTON
        self.btn_add_edit.setText(translator.main_trans.json_i18n_dic["btn_edit"])

        self.btn_del = QPushButton()
        self.btn_del.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_del.setText(translator.main_trans.json_i18n_dic["btn_del"])
        self.lay_main2.insertWidget(9, self.btn_del)
        self.btn_del.clicked.connect(self.delete_time_block)

        # 3. SET INFO INTO EDIT/DEL WINDOW BASED ON SELECTED TIME BLOCK DATA
        self.list_day.setCurrentIndex(index_list_day)
        self.list_category.setCurrentIndex(index_list_cat)

        arr_sel_time = [
            [self.spin_hour_from, int(hour_from)],
            [self.spin_minute_from, int(minute_from)],
            [self.spin_hour_to, int(hour_to)],
            [self.spin_minute_to, int(minute_to)],
        ]
        for x in arr_sel_time:
            x[0].setValue(x[1])

        self.ledit_desc.setText(desc)

        # 4. SELECTED TIME BLOCK REFERENCE
        self.time_block = time_block

        # 5. SELECTED TIME BLOCK PREVIOUS LAYOUT AND PREVIOUS INDEX
        self.previous_layout = shared.sliced_dic_lay[index_list_day - 1]
        self.previous_index = shared.sliced_dic_lay[index_list_day - 1].indexOf(
            self.time_block
        )

    def check_info(self):

        # 1. REMOVE SELECTED TIME BLOCK FROM LAYOUT
        self.previous_layout.removeWidget(self.time_block)

        # 2. CHECK CONDITION
        if (
            self.list_day.currentIndex() != 0
            and self.list_category.currentIndex() != 0
            and self.check_time()
        ):

            # GENERATE TIME BLOCK
            self.make_time_block()

            # DELETE PREVIOUSLY SELECTED TIME BLOCK
            self.time_block.deleteLater()

            # CLOSE AND DELETE EDIT/DEL WINDOW
            self.close()
            self.deleteLater()
        else:

            # REINSERT PREVIOUSLY SELECTED TIME BLOCK TO LAYOUT
            self.previous_layout.insertWidget(
                self.previous_index, self.time_block, self.time_block.duration
            )

            # DISPLAY ERROR
            self.lbl_error.setText(translator.main_trans.json_i18n_dic["error"])
            self.lbl_error.setWordWrap(True)

            # START 5-SECOND TIMER TO DELAY ERROR CLEARANCE
            self.timer.start(5000)
            self.timer.timeout.connect(lambda: self.clear_error())

    def delete_time_block(self):

        # 1. DELETE SELECTED TIME BLOCK
        self.time_block.deleteLater()

        # 2. CLOSE AND DELETE EDIT/DEL WINDOW
        self.close()
        self.deleteLater()
