import pandas as pd
from datetime import datetime
from sklearn.preprocessing import OneHotEncoder
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split


from src.helper.helper import etl_log

def process_preprocessing(df):
    try:
        categorical_cols = ['transmission', 'color', 'interior', 'brand_car_id', 'id_state']
        numerical_cols = ['year', 'condition', 'odometer', 'mmr']
        target_col = 'selling_price'
        feature_cols = categorical_cols + numerical_cols
        
        df = df[feature_cols + [target_col]].copy()

        df['brand_car_id'] = df['brand_car_id'].astype(str)
        df['id_state']     = df['id_state'].astype(str)

        df['color'] = df['color'].replace('unknown', '—')
        df['interior'] = df['interior'].replace('unknown', '—')
        df['transmission'] = df['transmission'].replace('unknown', '—')

        # drop nulls
        df = df.dropna(subset=[target_col])
        df = df[df[target_col] > 0]

        encoder = OneHotEncoder(handle_unknown='ignore', sparse_output=False)
        encoded_array = encoder.fit_transform(df[categorical_cols])
        encoded_cols  = encoder.get_feature_names_out(categorical_cols)
        df_encoded    = pd.DataFrame(encoded_array, columns=encoded_cols, index=df.index)

        scaler = StandardScaler()
        scaled_array = scaler.fit_transform(df[numerical_cols])
        df_scaled    = pd.DataFrame(scaled_array, columns=numerical_cols, index=df.index)

        df_processed = pd.concat([df_encoded, df_scaled, df[[target_col]]], axis=1)

        print(f"Preprocessing selesai. Shape: {df_processed.shape}")

        log_message = {
            "step" : "preprocessing",
            "component" : "warehouse",
            "status" : "success",
            "table_name" : 'car_sales',
            "etl_date" : datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        return df_processed, encoder, scaler

    except Exception as e:
        log_message = {
            "step" : "preprocessing",
            "component" : "warehouse",
            "status" : "failed",
            "table_name" : 'car_sales',
            "etl_date" : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "error_msg" : str(e)
        }

    finally:
        etl_log(log_message)

def split_data(df_processed, target_col):
    try:
        X = df_processed.drop(columns=[target_col])
        y = df_processed[target_col]

        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        log_message = {
            "step" : "split_data",
            "component" : "warehouse",
            "status" : "success",
            "table_name" : 'car_sales',
            "etl_date" : datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        return X_train, X_test, y_train, y_test


    except Exception as e:
        log_message = {
            "step" : "split_data",
            "component" : "warehouse",
            "status" : "failed",
            "table_name" : 'car_sales',
            "etl_date" : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "error_msg" : str(e)
        }

    finally:
        etl_log(log_message)

