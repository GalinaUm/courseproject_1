from pprint import pprint

import pandas as pd

from src.reports import spending_by_category
from src.utils import read_transactions_xlsx


data = read_transactions_xlsx("../data/operations.xlsx")
df = pd.DataFrame(data)


print(spending_by_category(df, "Супермаркеты", "2020-09-12 16:15:15"))



#
# if __name__ == '__main__':
#     print(spending_by_category(df, "Супермаркеты", "31.09.21"))