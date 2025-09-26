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


def get_last_four(input_string:str) -> str:
    """
    Возвращает последние 4 цифры номера
    """
    if input_string:
        return input_string[-4:]
    return "None"


def get_cashback(total_spent: float) -> float:
    """
    Функция для расчёта кэшбэка
    """
    return round((total_spent / 100), 2)


def filter_by_state(data: list[dict], state: str = "OK") -> list[dict]:
    """
    Фильтрует список словарей по значению ключа 'state'.
    """
    if not data:
        raise ValueError("Пустой список")

    new_data = list()

    for item in data:
        if item.get("Статус") == state:
            new_data.append(item)

    return new_data


def get_top_transactions(transactions: list[dict]) -> list[dict]:
    transaction_data = sorted(transactions, key=lambda x: abs(x["Сумма платежа"]), reverse=True)[:5]
    result = []

    for index, transaction in enumerate(transaction_data, 1):
        transaction_info = dict(
            data=transaction['Дата платежа'],
            amount=transaction['Сумма платежа'],
            category=transaction['Категория'],
            description=transaction['Описание'],
            datatime=transaction['Дата операции'],
            status=transaction['Статус']
        )

        result.append(transaction_info)
    return result

data_temp = read_transactions_xlsx("../data/operations.xlsx")
filter_date = filter_by_state(data_temp)

pprint(get_top_transactions(filter_date))






