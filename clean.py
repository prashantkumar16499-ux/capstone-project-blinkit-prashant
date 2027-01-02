import pandas as pd

orders = pd.read_csv('orders_raw.csv')
orders = orders[orders['status'] != 'cancelled']
orders = orders.dropna()
orders.to_csv('orders_clean.csv', index=False)
print("Data cleaned successfully!")
