import itertools

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QAction
from PyQt6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMenu,
    QMenuBar,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from . import dist_path
from . import extra_window
from . import save_load
from . import shared
from . import theme
from . import translator


class MenuCust(QMenu):

    def __init__(self):
        super().__init__()

    # TRANSLATE TEXT
    def update_txt(self, key_arg):
        self.setTitle(translator.main_trans.json_i18n_dic[key_arg])


class MenuActionCust(QAction):

    def __init__(self):
        super().__init__()

    # TRANSLATE TEXT
    def update_txt(self, key_arg):
        self.setText(translator.main_trans.json_i18n_dic[key_arg])


class DayLabelCust(QLabel):

    def __init__(self, key_arg):
        super().__init__()

        self.key = key_arg

    # TRANSLATE TEXT
    def update_txt(self, key_arg):
        self.setText(f"{translator.main_trans.json_i18n_dic[key_arg]}")

    # GENERATE ADD WINDOW
    def mousePressEvent(self, a0):
        add_window = extra_window.AddWindow(self.key)
        add_window.exec()


class MainWindowObj(QMainWindow):

    def __init__(self):
        super().__init__()

        # 1. TITLE
        self.setWindowTitle("Time Pub")

        # 2. MENU BAR
        menu_bar = QMenuBar()
        self.setMenuBar(menu_bar)

        # 3. MENU & ACTION (FILE)
        menu0 = MenuCust()
        menu_bar.addMenu(menu0)

        self.act_mn0A = MenuActionCust()
        self.act_mn0B = MenuActionCust()
        self.act_mn0C = MenuActionCust()
        self.act_mn0D = MenuActionCust()

        arr_act_mn0 = [
            [self.act_mn0A, self.new_file],
            [self.act_mn0B, self.open_file],
            [self.act_mn0C, self.save_file],
            [self.act_mn0D, self.save_as_file],
        ]
        for x in arr_act_mn0:
            menu0.addAction(x[0])
            x[0].triggered.connect(x[1])

        # 4. MENU & ACTION (LANGUAGE)
        menu1 = MenuCust()
        menu_bar.addMenu(menu1)

        self.act_mn1A = MenuActionCust()
        self.act_mn1B = MenuActionCust()

        arr_act_mn1 = [[self.act_mn1A, "en"], [self.act_mn1B, "ja"]]
        for x in arr_act_mn1:
            menu1.addAction(x[0])

            # ".triggered" SENDS A BOOLEAN (FALSE BY DEFAULT)
            # IT NEEDS TO BE CONTAINED IN "checked"
            x[0].triggered.connect(
                lambda checked, lang_arg=x[1]: self.change_lang(lang_arg)
            )

        # 5. LAYOUT (MAIN)
        lay_main = QHBoxLayout()

        # 6. LAYOUT & LABEL (DAY)
        lay_day1 = QVBoxLayout()
        lay_day2 = QVBoxLayout()
        lay_day3 = QVBoxLayout()
        lay_day4 = QVBoxLayout()
        lay_day5 = QVBoxLayout()
        lay_day6 = QVBoxLayout()
        lay_day7 = QVBoxLayout()

        lbl_day1 = DayLabelCust("d_mon")
        lbl_day2 = DayLabelCust("d_tues")
        lbl_day3 = DayLabelCust("d_wed")
        lbl_day4 = DayLabelCust("d_thurs")
        lbl_day5 = DayLabelCust("d_fri")
        lbl_day6 = DayLabelCust("d_sat")
        lbl_day7 = DayLabelCust("d_sun")

        arr_lay_lbl_day = [
            [lay_day1, lbl_day1],
            [lay_day2, lbl_day2],
            [lay_day3, lbl_day3],
            [lay_day4, lbl_day4],
            [lay_day5, lbl_day5],
            [lay_day6, lbl_day6],
            [lay_day7, lbl_day7],
        ]
        for x in arr_lay_lbl_day:
            lay_main.addLayout(x[0], 1)
            x[0].addWidget(x[1], 0)
            x[1].setAlignment(Qt.AlignmentFlag.AlignHCenter)
            x[1].setStyleSheet(theme.lbl_day_style_sheet)

        # 7. WIDGET & SCROLL (MAIN)
        main_widget = QWidget()
        main_widget.setLayout(lay_main)

        main_scroll = QScrollArea()
        main_scroll.setWidget(main_widget)
        main_scroll.setWidgetResizable(True)
        self.setCentralWidget(main_scroll)

        # 8. CURRENT PATH
        shared.current_path = dist_path.get_root_path()

        # 9. REFERENCES
        shared.main_window = self

        shared.menu0 = menu0
        shared.menu1 = menu1

        shared.act_mn0A = self.act_mn0A
        shared.act_mn0B = self.act_mn0B
        shared.act_mn0C = self.act_mn0C
        shared.act_mn0D = self.act_mn0D
        shared.act_mn1A = self.act_mn1A
        shared.act_mn1B = self.act_mn1B

        shared.lbl_day1 = lbl_day1
        shared.lbl_day2 = lbl_day2
        shared.lbl_day3 = lbl_day3
        shared.lbl_day4 = lbl_day4
        shared.lbl_day5 = lbl_day5
        shared.lbl_day6 = lbl_day6
        shared.lbl_day7 = lbl_day7

        shared.lay_day1 = lay_day1
        shared.lay_day2 = lay_day2
        shared.lay_day3 = lay_day3
        shared.lay_day4 = lay_day4
        shared.lay_day5 = lay_day5
        shared.lay_day6 = lay_day6
        shared.lay_day7 = lay_day7

        local_dic_menu = [
            [shared.main_window, "main_window"],
            [shared.menu0, "mn_file"],
            [shared.menu1, "mn_language"],
            [shared.act_mn0A, "f_new"],
            [shared.act_mn0B, "f_open"],
            [shared.act_mn0C, "f_save"],
            [shared.act_mn0D, "f_save_as"],
            [shared.act_mn1A, "l_en"],
            [shared.act_mn1B, "l_ja"],
            [shared.lbl_day1, "d_mon"],
            [shared.lbl_day2, "d_tues"],
            [shared.lbl_day3, "d_wed"],
            [shared.lbl_day4, "d_thurs"],
            [shared.lbl_day5, "d_fri"],
            [shared.lbl_day6, "d_sat"],
            [shared.lbl_day7, "d_sun"],
            [shared.lay_day1, "lay_day1"],
            [shared.lay_day2, "lay_day2"],
            [shared.lay_day3, "lay_day3"],
            [shared.lay_day4, "lay_day4"],
            [shared.lay_day5, "lay_day5"],
            [shared.lay_day6, "lay_day6"],
            [shared.lay_day7, "lay_day7"],
        ]
        for x in local_dic_menu:
            shared.update_dic_menu(x[1], x[0])

        # 10. SLICED DICTIONARY MENU (INITIAL UI)
        shared.sliced_dic_menu = tuple(itertools.islice(shared.dic_menu.items(), 0, 15))

        # 11. SLICED DICTIONARY MENU (LAYOUTS)
        shared.sliced_dic_lay = tuple(
            itertools.islice(shared.dic_menu.values(), 15, 22)
        )

        # 12. START TRANSLATION
        translator.main_trans.lang_load(
            translator.main_trans.cur_lang_addr, shared.sliced_dic_menu
        )

    def change_lang(self, lang):
        match lang:
            case "en":
                translator.main_trans.cur_lang_addr = translator.main_trans.en_addr
            case "ja":
                translator.main_trans.cur_lang_addr = translator.main_trans.ja_addr
        translator.main_trans.lang_load(
            translator.main_trans.cur_lang_addr, shared.sliced_dic_menu
        )

    @staticmethod
    # GENERATE EDIT/DEL WINDOW
    def edit_del_time_block(
        time_block,
        index_list_day,
        index_list_cat,
        hour_from,
        minute_from,
        hour_to,
        minute_to,
        desc,
    ):
        edit_del_window = extra_window.EditDelWindow(
            time_block,
            index_list_day,
            index_list_cat,
            hour_from,
            minute_from,
            hour_to,
            minute_to,
            desc,
        )
        edit_del_window.exec()

    # SAVE/LOAD
    def new_file(self):
        save_load.new_file()

    def open_file(self):
        shared.current_path = save_load.open_file(self)

    def save_file(self):
        save_load.save_file(self)

    def save_as_file(self):
        shared.current_path = save_load.save_file_as(self)
