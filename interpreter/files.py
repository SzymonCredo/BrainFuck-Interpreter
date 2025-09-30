import json
import os

dir = os.path.dirname(__file__) + "\\"  # author TOMASZ ŁOIN

with open(dir + 'settings.json', encoding="UTF-8") as file_settings:
    settings: dict = json.load(file_settings)
with open(dir + 'commend_list.json', encoding="UTF-8") as com_file:
    com = json.load(com_file)
with open(dir + 'application_info.json', encoding="UTF-8") as app_file:
    app_info = json.load(app_file)

del file_settings, com_file, app_file
del os
