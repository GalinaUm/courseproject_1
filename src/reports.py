import functools
from datetime import datetime
from pprint import pprint
from typing import Any, Callable, Optional

import pandas as pd
from dateutil.relativedelta import relativedelta

from src.utils import get_date, filter_by_date

def spending_by_category(transactions: pd.DataFrame,
                         category: str,
                         date: Optional[str] = None) -> pd.DataFrame:
    end_date = datetime.now()
    if date is not None:
        end_date = datetime.strptime(date, "%Y-%m-%d %H:%M:%S").date()


    start_date = end_date - relativedelta(months=3)

    start_date_formated = datetime.strftime(start_date, "%Y-%m-%d %H:%M:%S")
    end_date_formated = datetime.strftime(end_date, "%Y-%m-%d %H:%M:%S")

    start_date_str = get_date(start_date_formated)
    end_date_str = get_date(end_date_formated)

    transactions_list = transactions.to_dict(orient="records")
    data_filtered = filter_by_date(transactions_list, start_date_str, end_date_str)

    data = pd.DataFrame(data_filtered)

    category_data = data[data["Категория"] == category]
    data = category_data.groupby("Категория")["Сумма платежа"].sum()
    result = pd.DataFrame(data)
    return result



# def spending_by_category(transactions: pd.DataFrame,
#                          category: str,
#                          date: Optional[str] = None) -> pd.DataFrame:

    # global date_end_formated
    # if date is None:
    #     date_end_formated = datetime.now()
    #
    # elif date:
    #     date_end = get_date(date)
    #     date_end_formated = datetime.strptime(date_end, "%d.%m.%Y")
    #
    # date_start = date_end_formated - relativedelta(months=3)

    # end_date = datetime.now()
    # start_date = end_date - relativedelta(months=3)
    #
    # start_date_formated = datetime.strftime(start_date, "%Y-%m-%d %H:%M:%S")
    # end_date_formated = datetime.strftime(end_date, "%Y-%m-%d %H:%M:%S")
    #
    # start_date_str = get_date(start_date_formated)
    # end_date_str = get_date(end_date_formated)
    #
    # transactions_list = transactions.to_dict(orient="records")
    #
    # # filtered_transactions = filter_by_date(transactions_list, start_date_str, end_date_str)
    #
    # category_df = transactions[transactions["Категория"] == category]
    # data = category_df.groupby("Категория")["Сумма платежа"].sum()
    # result = pd.DataFrame(data).to_dict(orient="records")
    # # result_frame = pd.DataFrame(result)
    # filtered_transactions = filter_by_date(transactions_list, start_date_str, end_date_str)
    # pprint(filtered_transactions)
    #
    #
    # # return result_frame



































def log(filename: Optional[str] = None) -> Callable:
    """
    Декоратор для логирования вызовов функции.
    Логирует успешное выполнение функции или возникшие исключения.
    Логи можно выводить в консоль (по умолчанию) или записывать в файл.
    """

    def decorator(func: Callable) -> Callable:
        """
        Принимает функцию, которую надо обернуть,
        возвращает обернутую функцию с логированием.
        """

        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            """
            Обертка, которая собственно выполняет функцию
            и логирует результат или ошибку
            """
            try:
                result = func(*args, **kwargs)
                message = f"{func.__name__} ok"
                if filename:
                    with open(filename, "a", encoding="utf-8") as f:
                        f.write(message + "\n")
                else:
                    print(message)
                return result
            except Exception as e:
                error_message = f"{func.__name__} error: {type(e).__name__}. Inputs: {args}, {kwargs}"
                if filename:
                    with open(filename, "a", encoding="utf-8") as f:
                        f.write(error_message + "\n")
                else:
                    print(error_message)
                    raise

        return wrapper

    return decorator


# @log(filename="log.txt")
# def my_function(x, y):
#     return x + y


# if __name__ == "__main__":
#     print(my_function(1, 2))
