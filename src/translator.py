import ctypes
import json
import locale
import sys

from . import dist_path
from . import shared


class TranslationError(Exception):
    pass


class Translation:

    def __init__(self):

        # 1. TRANSLATION DICTIONARY INITIALIZATION
        self.json_i18n_dic = None

        # 2. TRANSLATION ADDRESS INITIALIZATION
        self.en_addr = dist_path.get_resource_path("assets", "i18n", "en.json")
        self.ja_addr = dist_path.get_resource_path("assets", "i18n", "ja.json")
        self.cur_lang_addr = None

        # 3. DETECT OS UPON APPLICATION START
        self.sys_detect()

    def sys_detect(self):
        if sys.platform.startswith("win"):
            self.win_lang_detect()
        else:
            self.mac_linux_lang_detect()

    def match_lang(self, lang_code):

        # 1. TAKE THE FIRST 2-3 CHARACTERS OF LANGUAGE CODE
        split_lang_code = lang_code.split("_")[0]

        # 2. MATCH THE FIRST 2-3 CHARACTERS OF LANGUAGE CODE
        match split_lang_code:
            case "ja":
                self.cur_lang_addr = self.ja_addr
            case _:
                self.cur_lang_addr = self.en_addr

    def win_lang_detect(self):

        # 1. LOAD "kernel32" LIBRARY
        windll = ctypes.windll.kernel32

        # 2. CALL "GetUserDefaultUILanguage" FUNCTION
        lang_id = windll.GetUserDefaultUILanguage()

        # 3. CONVERT "language ID" TO "locale name"
        lang_code = locale.windows_locale[lang_id]

        # 4. MATCH LANGUAGE CODE
        self.match_lang(lang_code)

    def mac_linux_lang_detect(self):

        # GET LANGUAGE CODE
        try:
            lang_code, encoding = locale.getdefaultlocale()

            # MATCH LANGUAGE CODE
            self.match_lang(lang_code)

        # IF LANGUAGE CODE WAS NOT FOUND
        except (ValueError, OSError) as e:
            print(f"Warning: Failed to determine OS locale. Error: {e}")

            # USE DEFAULT LANGUAGE SETTING
            lang_code = None
            self.match_lang(lang_code)

    def lang_load(self, lang_addr, sliced_dic_all_arg):

        # OPEN TRANSLATION FILE
        try:
            with open(lang_addr, encoding="utf-8") as f:
                self.json_i18n_dic = json.load(f)

        # IF TRANSLATION FILE WAS INCORRECT
        except json.JSONDecodeError as err:
            raise ValueError(
                f"The file '{lang_addr}' contains invalid JSON: {err}"
            ) from err

        # IF TRANSLATION FILE WAS NOT FOUND
        except FileNotFoundError as err:
            raise TranslationError(
                f"The specified file {lang_addr} was not found."
            ) from err

        # TRANSLATING MENU
        for key, val in sliced_dic_all_arg:
            val.update_txt(key)

        # TRANSLATING TIME BLOCK
        for lay in shared.sliced_dic_lay:
            for i in range(1, lay.count()):
                layout_obj = lay.itemAt(i).widget()
                layout_obj.update_txt()


# MAIN TRANSLATOR INSTANTIATION
main_trans = Translation()
