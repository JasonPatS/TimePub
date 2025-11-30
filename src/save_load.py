import json

from PyQt6.QtWidgets import QFileDialog

from . import dist_path
from . import shared
from . import time_block
from . import translator


# CLEAR UP DATA ON "shared.dic_save_load"
def remove_data_from_dic():
    for val in shared.dic_save_load.values():
        val.clear()


# REMOVE AND DELETE TIME BLOCKS FROM LAYOUT
def remove_object_from_lay():
    for lay in shared.sliced_dic_lay:
        while lay.count() > 1:
            layout_obj = lay.itemAt(1).widget()
            lay.removeWidget(layout_obj)
            layout_obj.deleteLater()


# INSERT DATA FROM "shared.dic_save_load" TO LAYOUTS
def dic_to_lay():
    for val in shared.dic_save_load.values():
        for layout_obj in val:
            timeblock = time_block.TimeBlock(
                layout_obj["index_list_day"],
                layout_obj["index_list_cat"],
                layout_obj["hour_from"],
                layout_obj["minute_from"],
                layout_obj["hour_to"],
                layout_obj["minute_to"],
                layout_obj["desc"],
            )
            shared.sliced_dic_lay[layout_obj["index_list_day"] - 1].addWidget(
                timeblock, layout_obj["duration"]
            )


# INSERT DATA FROM LAYOUTS to "shared.dic_save_load"
def lay_to_dic():
    for lay in shared.sliced_dic_lay:
        for i in range(1, lay.count()):
            layout_obj = lay.itemAt(i).widget()
            dic_save_load_format = {
                "index_list_day": layout_obj.get_index_list_day(),
                "index_list_cat": layout_obj.get_index_list_cat(),
                "hour_from": layout_obj.get_hour_from(),
                "minute_from": layout_obj.get_minute_from(),
                "hour_to": layout_obj.get_hour_to(),
                "minute_to": layout_obj.get_minute_to(),
                "desc": layout_obj.get_desc(),
                "duration": layout_obj.get_duration(),
            }
            shared.dic_save_load[
                shared.key_sel_day[layout_obj.get_index_list_day() - 1]
            ].append(dic_save_load_format)


def new_file():
    shared.current_path = dist_path.get_root_path()
    remove_data_from_dic()
    remove_object_from_lay()


def open_file(main_window):
    file_path, selected_filter = QFileDialog.getOpenFileName(
        main_window,
        translator.main_trans.json_i18n_dic["f_open"],
        f"{dist_path.get_root_path()}",
        "(*.json)",
    )
    if file_path:
        with open(file_path, encoding="utf-8") as f:
            try:
                shared.dic_save_load = json.load(f)
            except json.JSONDecodeError as err:
                raise ValueError(
                    f"The file '{file_path}' contains invalid JSON: {err}"
                ) from err
        remove_object_from_lay()
        dic_to_lay()
        return file_path
    else:
        return shared.current_path


def save_file(main_window):
    if shared.current_path == dist_path.get_root_path():
        save_file_as(main_window)
    else:
        remove_data_from_dic()
        lay_to_dic()
        with open(shared.current_path, "w", encoding="utf-8") as f:
            json.dump(shared.dic_save_load, f, ensure_ascii=False)


def save_file_as(main_window):
    file_path, selected_filter = QFileDialog.getSaveFileName(
        main_window,
        translator.main_trans.json_i18n_dic["f_save_as"],
        shared.current_path or f"{dist_path.get_root_path()}",
        "(*.json)",
    )
    if file_path:
        remove_data_from_dic()
        lay_to_dic()
        if not file_path.endswith(".json"):
            file_path += ".json"
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(shared.dic_save_load, f, ensure_ascii=False)
        return file_path
    else:
        return shared.current_path
