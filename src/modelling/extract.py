import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from src.helper.helper import etl_log, read_etl_log
from datetime import datetime

load_dotenv()

DWH_DB_HOST=os.getenv("DWH_POSTGRES_HOST")
DWH_DB_USER=os.getenv("DWH_POSTGRES_USER")
DWH_DB_PASSWORD=os.getenv("DWH_POSTGRES_PASSWORD")
DWH_DB_PORT=os.getenv("DWH_POSTGRES_PORT")
DWH_DB_NAME=os.getenv("DWH_POSTGRES_DB")


def extract_from_warehouse(table_name: str) -> str:
    try:
        
        # Create connection to the source database
        conn = create_engine(f"postgresql://{DWH_DB_USER}:{DWH_DB_PASSWORD}@{DWH_DB_HOST}:{DWH_DB_PORT}/{DWH_DB_NAME}")
        
        # Get data from previous process
        filter_log = {
            "step" : "load",
            "component" : "bucket",
            "status" : "success",
            "table_name" : table_name
        }
        
        # Get the last successful extraction date
        etl_date = read_etl_log(filter_params=filter_log)
        
        # If no previous extraction has been recorder (etl_date is empty), set etl_date to '1111-01-01' indicating initial load
        # Otherwise, retrieve data added since the last successful extraction (etl_date)
        
        if (etl_date["max"][0] == None):
            etl_date = "1111-01-01"
            
        else:
            etl_date = etl_date['max'][0]
        
        # Construct a query to select all columns from the specified table name where 'created_at' is greater than the etl_date
        
        """
        SELECT *
        FROM customers
        WHERE created_at > :etl_date
        """

        # Read the sql file    
        # query = sqlalchemy.text(read_sql(table_name))
        query = f"SELECT * FROM {table_name} WHERE created_at > %s::timestamp"
        
        # Execute the query
        df = pd.read_sql(sql=query, con=conn, params=(etl_date,))
        
        # Create a success log message
        log_message = {
            "step" : "extract",
            "component" : "warehouse",
            "status" : "success",
            "table_name" : table_name,
            "etl_date" : datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        # Return the extracted data if successful
        return df
        
    except Exception as e:
        # Create a failed log message
        log_message = {
            "step" : "extract",
            "component" : "warehouse",
            "status" : "failed",
            "table_name" : table_name,
            "etl_date" : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "error_msg" : str(e)
        }
        
    finally:
        # Save the log message
        etl_log(log_message)
