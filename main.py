import os
from dotenv import load_dotenv

from src.staging.extract import extract_sheet, extract_database, extract_api
from src.staging.transform import transform_car_sales
from src.staging.load import load_to_staging
from src.warehouse.extract import extract_from_staging
from src.warehouse.transform import transform_carsales
from src.warehouse.load import load_to_warehouse
from src.modelling.extract import extract_from_warehouse
from src.modelling.preprocessing import process_preprocessing, split_data
from src.modelling.modelling import train_model
from src.modelling.evaluate_model import evaluate_model
from src.modelling.load import save_model
from src.profiling.data_profiling import generate_profiling_report

load_dotenv()

SPREADSHEET_KEY=os.getenv("SPREADSHEET_KEY")
CRED_PATH=os.getenv("CRED_PATH")
API_URL=os.getenv("API_URL")


if __name__ == "__main__":
    print("=" * 50)
    print("Starting the ETL and Modelling Pipeline...")
    print("=" * 50)

    print("=" * 50)
    print("Extracting data from source...")
    print("=" * 50)

    df_car_sales = extract_database(table_name="car_sales")
    df_car_brand = extract_sheet(sheet_name="brand_car", spreadsheet_key=SPREADSHEET_KEY, cred_path=CRED_PATH)
    df_us_states = extract_api(api_url=API_URL, table_name="regions")

    print("=" * 50)
    print("Generating profiling report...")
    print("=" * 50)

    dataframes = {
        'car_sales': df_car_sales,
        'brand_car': df_car_brand,
        'regions': df_us_states
    }

    generate_profiling_report(dataframes=dataframes)

    print("=" * 50)
    print("Transforming data from source...")
    print("=" * 50)

    transformed_car_sales = transform_car_sales(df=df_car_sales)

    print("=" * 50)
    print("Loading data to staging...")
    print("=" * 50)

    load_to_staging(
        data=df_us_states, 
        schema='public', 
        table_name='us_state', 
        idx_name='id_state'
        )
    
    load_to_staging(
        data=df_car_brand, 
        schema='public', 
        table_name='car_brand', 
        idx_name='brand_car_id'
        )
    
    load_to_staging(
        data=transformed_car_sales, 
        schema='public', 
        table_name='car_sales', 
        idx_name='id_sales'
        )
    
    print("=" * 50)
    print("Extracting data from staging...")
    print("=" * 50)

    stg_car_sales = extract_from_staging(table_name='car_sales')
    stg_car_brand = extract_from_staging(table_name='car_brand')
    stg_us_states = extract_from_staging(table_name='us_state')

    print("=" * 50)
    print("Transforming data from staging...")
    print("=" * 50)

    transformed_stg = transform_carsales(df=stg_car_sales, df_car_brand=stg_car_brand, df_us_states=stg_us_states)

    print("=" * 50)
    print("Loading data to warehohuse...")
    print("=" * 50)

    load_to_warehouse(data=transformed_stg, schema='public', table_name='car_sales', idx_name='id_sales_nk')


    print("=" * 50)
    print("Extracting data from warehohuse...")
    print("=" * 50)

    df = extract_from_warehouse(table_name='car_sales')

    print('Start preprocessing data...')
    df_processed, encoder, scaler = process_preprocessing(df)

    print('Start splitting data...')
    X_train, X_test, y_train, y_test = split_data(df_processed, target_col='selling_price')

    print('Start training model...')
    model = train_model(X_train, y_train)

    print('Start evaluating model...')
    metrics = evaluate_model(model, X_test, y_test)

    print('Saving the model to the bucket...')
    save_model(model, encoder, scaler)

    print("=" * 50)
    print("Finished the ETL and Modelling Pipeline...")
    print("=" * 50)


