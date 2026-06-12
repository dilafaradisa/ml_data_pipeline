import pandas as pd
from src.helper.helper import etl_log
from datetime import datetime

def transform_car_sales(df: pd.DataFrame) -> pd.DataFrame:
    try:
        columns_to_select = [
            'id_sales',
            'year',
            'brand_car',
            'transmission',
            'state',
            'condition',
            'odometer',
            'color',
            'interior',
            'mmr',
            'sellingprice'   
        ]
        df = df[columns_to_select].copy()

        df['year'] = df['year'].astype(str)
        df['odometer'] = df['odometer'].astype(str)
        df["condition"] = df["condition"].astype(str)
        df["mmr"] = df["mmr"].astype(str)
        df["sellingprice"] = df["sellingprice"].astype(str)


        log_message = {
            "step" : "transform",
            "component" : "source",
            "status" : "success",
            "table_name" : 'car_sales',
            "etl_date" : datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        return df
    
    except Exception as e:
        
        log_message = {
            "step" : "transform",
            "component" : "source",
            "status" : "failed",
            "table_name" : 'car_sales',
            "etl_date" : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "error_msg" : str(e)
        }
    
    finally:
        etl_log(log_message)