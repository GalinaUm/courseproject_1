import datetime
import os
from pprint import pprint
import requests
from dotenv import load_dotenv
from datetime import datetime

import pandas as pd

load_dotenv('../.env')

API_KEY_FOR_CURRENT_EXCHANGE_RATE = os.getenv('API_KEY_FOR_CURRENT_EXCHANGE_RATE')
API_KEY_FOR_ALPHA_VANTAGE = os.getenv('API_KEY_FOR_ALPHA_VANTAGE')

def get_greeting():
    """
    Возвращает приветствие в зависимости
    от текущего времени.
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
    Функция для считывания финансовых операций из Excel.
    """
    xlsx_data = pd.read_excel(file_path)
    return xlsx_data.to_dict(orient="records")


def get_last_four(input_string:str) -> str:
    """
    Возвращает последние 4 цифры номера.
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
    Фильтрует список словарей по значению ключа 'Статус'.
    """
    if not data:
        raise ValueError("Пустой список")

    new_data = list()

    for item in data:
        if item.get("Статус") == state:
            new_data.append(item)

    return new_data


def get_top_transactions(transactions: list[dict]) -> list[dict]:
    """
    Создает список из 5 словарей, отсортированных по величине сумме платежа.
    """

    transaction_data = sorted(transactions, key=lambda x: abs(x["Сумма платежа"]), reverse=True)[:5]
    result = []

    for index, transaction in enumerate(transaction_data, 1):
        transaction_info = dict(
            data=transaction['Дата платежа'],
            amount=transaction['Сумма платежа'],
            category=transaction['Категория'],
            description=transaction['Описание'],
            # datatime=transaction['Дата операции'],
            # status=transaction['Статус']
        )

        result.append(transaction_info)
    return result


def get_current_exchange_rate(currency_code) -> float:
    """
    Функция, показывающая текущий курс валют
    """

    url = "https://api.apilayer.com/exchangerates_data/latest"

    headers = {"apikey": API_KEY_FOR_CURRENT_EXCHANGE_RATE}
    params = {"symbols": "RUB", "base": currency_code}

    response = requests.get(url, headers=headers, params=params)

    response_to_float = round(float(response.json()["rates"]["RUB"]), 2)
    return response_to_float


def get_stock(stocks: list) -> list:
    """
    Функция, показывающая текущий курс акций
    """
    url = "https://www.alphavantage.co/query"

    result = []
    for stock in stocks:
        params = {"function": "GLOBAL_QUOTE", "symbol": stock, "apikey": API_KEY_FOR_ALPHA_VANTAGE}
        response = requests.get(url, params=params)

        global_quote = response.json().get("Global Quote")
        if global_quote is not None:
            response_to_float = float(response.json()["Global Quote"]["05. price"])
            stocks_info = dict(stock=stock, price=round(response_to_float, 2))
            result.append(stocks_info)
        else:
            # logger.warning(f"The request ended with an error {response.json()}")
            result.append(response.json())

    return result


def get_date(date: str) -> str:
    """
    Возвращает дату из формата ГГГГ-ММ-ДД в ДД.ММ.ГГГГ
    """

    year = date[:4]
    month = date[5:7]
    day = date[8:10]
    new_date = day + "." + month + "." + year

    try:
        datetime.strptime(new_date, "%d.%m.%Y")
        return new_date
    except ValueError:
        return date


def filter_by_date(data: list[dict], start_date: str, end_date: str) -> list[dict]:
    """
    Фильтрует список словарей в промежутке star_date и  end_date по значению Дата платежа
    """

    start_dt = datetime.strptime(start_date, "%d.%m.%Y")
    end_dt = datetime.strptime(end_date, "%d.%m.%Y")

    filter_date = []
    for item in data:
        date_value = str(item["Дата платежа"]).strip().lower()
        if date_value == "nan" or date_value == "":
            continue

        item_date = datetime.strptime(str(item["Дата платежа"]), "%d.%m.%Y")

        if start_dt <= item_date <= end_dt:
            filter_date.append(item)

    return filter_date

# data_temp = read_transactions_xlsx("../data/operations.xlsx")
# filter_date = filter_by_state(data_temp)
#
# pprint(get_top_transactions(filter_date))



pprint(get_stock(["AAPL", "AMZN", "GOOGL", "MSFT", "TSLA"]))






