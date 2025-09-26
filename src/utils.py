import datetime
from pprint import pprint

import pandas as pd


def get_greeting():
    """
    Возвращает приветствие в зависимости
    от текущего времени
    """

    message = ''

    now_hour = datetime.datetime.now().hour

    if 6 <= now_hour < 12:
        message = 'Доброе утро'
    elif 12 <= now_hour < 18:
        message = 'Добрый день'
    elif 18 <= now_hour < 24:
        message = 'Добрый вечер'

    return message

def read_transactions_xlsx(file_path: str) -> list[dict]:
    """
    Функция для считывания финансовых операций из Excel
    """
    xlsx_data = pd.read_excel(file_path)
    return xlsx_data.to_dict(orient="records")

pprint(read_transactions_xlsx("../data/operations.xlsx"))






