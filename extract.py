import pandas as pd

def read_data():
    raw_data=pd.read_csv('transaction_data 2.csv')
    return raw_data