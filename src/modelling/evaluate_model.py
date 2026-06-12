import numpy as np
from datetime import datetime
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from src.helper.helper import etl_log

def evaluate_model(model, X_test, y_test):
    try:
        y_pred = model.predict(X_test)

        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        mae  = mean_absolute_error(y_test, y_pred)
        r2   = r2_score(y_test, y_pred)

        log_message = {
            "step" : "evaluate_model",
            "component" : "warehouse",
            "status" : "success",
            "table_name" : 'car_sales',
            "etl_date" : datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        return {"rmse": rmse, "mae": mae, "r2": r2}

    except Exception as e:
        log_message = {
            "step" : "evaluate_model",
            "component" : "warehouse",
            "status" : "failed",
            "table_name" : 'car_sales',
            "etl_date" : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "error_msg" : str(e)
        }

    finally:
        etl_log(log_message)