'''Filtering high-value transactions from a CSV file for targeted promotions.
: Identify and use only the most valuable customers or transactions for special promotions, 
such as VIP discounts or exclusive offers. '''

import pandas as pd

def transform_data(td):
    td=td.dropna()

    td1=td.groupby("customer_id")["amount"].sum().reset_index()
    mean1=td["amount"].mean()
    td2=td[td["amount"]>1000]
    td3=td2['customer_id'].tolist()
    td4=td[td['customer_id'].isin(td3)]
    return td2 

