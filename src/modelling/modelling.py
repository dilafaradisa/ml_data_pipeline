from datetime import datetime
from sklearn.linear_model import LinearRegression
from src.helper.helper import etl_log

def train_model(X_train, y_train):
    try:
        model = LinearRegression()
        model.fit(X_train, y_train)

        log_message = {
            "step" : "modelling",
            "component" : "warehouse",
            "status" : "success",
            "table_name" : 'car_sales',
            "etl_date" : datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        return model

    except Exception as e:
        log_message = {
            "step" : "modelling",
            "component" : "warehouse",
            "status" : "failed",
            "table_name" : 'car_sales',
            "etl_date" : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "error_msg" : str(e)
        }

    finally:
        etl_log(log_message)