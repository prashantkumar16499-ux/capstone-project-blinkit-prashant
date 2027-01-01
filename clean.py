import pandas as pd
orders=pd.read_csv('orders_raw.csv')
orders=orders.drop_duplicates()
orders=orders[orders'status'!='cancelled']
