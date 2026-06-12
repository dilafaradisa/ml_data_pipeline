import joblib
from datetime import datetime
from minio import Minio
from src.helper.helper import etl_log
from dotenv import load_dotenv
import os

load_dotenv()

ACCESS_KEY_MINIO=os.getenv("ACCESS_KEY_MINIO")
SECRET_KEY_MINIO=os.getenv("SECRET_KEY_MINIO")

def save_model(model, encoder, scaler):
    try:
        current_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        model_bundle = {
            'model':   model,
            'encoder': encoder,
            'scaler':  scaler
        }

        # Simpan ke buffer pakai joblib
        model_filename = f'car_price_model_{current_date}.pkl'
        joblib.dump(model_bundle, model_filename)
        
        client = Minio(
            "localhost:9000",
            access_key=ACCESS_KEY_MINIO,
            secret_key=SECRET_KEY_MINIO,
            secure=False
        )

        bucket = "ml-models"
        if not client.bucket_exists(bucket):
            client.make_bucket(bucket)

        client.fput_object(bucket, model_filename, model_filename)

        log_message = {
            "step" : "load",
            "component" : "bucket",
            "status" : "success",
            "table_name" : 'car_sales',
            "etl_date" : datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

    except Exception as e:
        log_message = {
            "step" : "load",
            "component" : "bucket",
            "status" : "failed",
            "table_name" : 'car_sales',
            "etl_date" : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "error_msg" : str(e)
        }
    
    finally:
        etl_log(log_message)