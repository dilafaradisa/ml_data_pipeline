import pandas as pd
import numpy as np
from datetime import datetime
from src.helper.helper import etl_log

def transform_carsales(df: pd.DataFrame, df_car_brand, df_us_states) -> pd.DataFrame:
    try:
        print('='*50)
        print("Start transforming data...")
        print('='*50)

        # drop data with unknown state, brand car
        df = df[df['state'].str.len() <= 2]

        df = df[df['brand_car'] != '']

        # drop data with null condition, mmr, odometer
        df = df.dropna(subset=['condition', 'mmr', 'odometer'])

        # replace unknown color, transmission, interrior with unknown
        df['color'] = df['color'].str.strip()
        df['color'] = df['color'].replace('', '—')
        df['color'] = df['color'].replace('16633', 'green')
        df['color'] = df['color'].replace('6388', 'blue')
        df['color'] = df['color'].replace('unknown', '—')

        df['transmission'] = df['transmission'].replace('', '—')
        df['transmission'] = df['transmission'].replace('Sedan', '—')
        df['transmission'] = df['transmission'].replace('unknown', '—')

        df['interior'] = df['interior'].str.strip()
        df['interior'] = df['interior'].replace('', '—')
        df['interior'] = df['interior'].replace('unknown', '—')

        # get id states and brand car id from dimension tables
        brand_mapping = dict(zip(df_car_brand['brand_name'], df_car_brand['brand_car_id']))
        df['brand_car_id'] = df['brand_car'].map(brand_mapping)

        state_mapping = dict(zip(df_us_states['code'], df_us_states['id_state']))
        df['id_state'] = df['state'].map(state_mapping)

        # convert datatype of year, condition, odometer, mmr, sellingprice to float
        df['condition'] = pd.to_numeric(df['condition'], errors='coerce', downcast='float')
        df['odometer'] = pd.to_numeric(df['odometer'], errors='coerce', downcast='float')
        df['mmr'] = pd.to_numeric(df['mmr'], errors='coerce', downcast='float')
        df['sellingprice'] = pd.to_numeric(df['sellingprice'], errors='coerce', downcast='float')

        # rename columns
        columns_to_rename = {
            'id_sales': 'id_sales_nk',
            'sellingprice': 'selling_price'
        }
        df = df.rename(columns=columns_to_rename)

        # select only needed columns
        columns_to_select = [
            'id_sales_nk',
            'year',
            'brand_car_id',
            'transmission',
            'id_state',
            'condition',
            'odometer',
            'color',
            'interior',
            'mmr',
            'selling_price',
            'created_at'
        ]

        df = df[columns_to_select]

        print('='*50)
        print("Finished transforming data...")
        print('='*50)

        log_message = {
            "step" : "transform",
            "component" : "staging",
            "status" : "success",
            "table_name" : 'car_sales',
            "etl_date" : datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        return df

    except Exception as e:
        log_message = {
            "step" : "transform",
            "component" : "staging",
            "status" : "failed",
            "table_name" : 'car_sales',
            "etl_date" : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "error_msg" : str(e)
        }

    finally:
        etl_log(log_message)


    