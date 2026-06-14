# Car Sales Data Pipeline & Price Prediction

## Requirement Gathering
### Business Background
PacCar is a growing automotive business operating multiple car sales branches across Indonesia. The management team wants to perform data-driven analysis and build a machine learning model to predict car selling prices. However, the data is scattered across multiple sources in different formats and systems, making it difficult and time consuming for the team to access, consolidate, and analyze the data manually.

### Problem Statement
|  | Problem | Impact |
|---|---|---|
| 1 | Data scattered across multiple sources (PostgreSQL, Google Sheets, API) with no central repository | Team must manually merge data from multiple tools to get complete analysis |
| 2 | No automated data pipeline; all consolidation done manually | High risk of human error, slow reporting cycle, wasted analyst time |
| 3 | Raw data contains inconsistencies, nulls, unknown values, and duplicate records | Unreliable reports and incorrect business decisions |
| 4 | Car price is set manually based on sales team intuition | Inconsistent pricing and potential loss of profit margin |
| 5 | No logging and error handling process for pipeline failures | Missing data in reports and difficult troubleshooting |

### Proposed Solutions
|  | Problem | Solution |
|---|---|---|
| 1 | Scattered data across sources | Build centralized staging layer in PostgreSQL to combine data from all sources into single schema |
| 2 | No automated pipeline | Develop ETL scripts for staging and warehouse layers |
| 3 | Inconsistent and dirty raw data | Apply data cleaning and validation (type casting, null handling, deduplication, standardization, brand & state mapping) |
| 4 | Manual pricing | Build a Linear Regression model to predict car selling price based on historical transaction data |
| 5 | No logging and error fallback | Implement structured ETL logging and store the trained model in MinIO Object Storage |
---
## Data Sources & Sink
### Source Systems
- **PostgreSQL** : car_sales
- **Google Sheets** : brand_car
- **REST API** : us_states (state code to state ID mapping)
### Sink
- **staging** : Raw data from all source systems is loaded into the staging database without any modifications.
- **warehouse** : Data from the staging layer is then transformed based on business requirements.
### Model Storage
MinIO (S3-compatible object storage) is used to store the trained machine learning model and preprocessing artifacts (encoder, scaler).
---
## Tech Stack
| Category | Tool | Purpose |
|---|---|---|
| Containerization | Docker Compose | Used to run PostgreSQL (source, staging, warehouse, log) and MinIO services in containers |
| Pipeline Language | Python | Used to build the core logic for extracting, transforming, loading, and modelling |
| Spreadsheet Connector | gspread + google-auth | Fetch brand car mapping data from Google Sheets via Service Account |
| API | requests | Fetch US states mapping data |
| Machine Learning | scikit-learn | Preprocessing (encoding, scaling) and Linear Regression modelling |
| Model Serialization | joblib | Save and load trained model bundle |
| Object Storage | MinIO | Stores the trained ML model for deployment |
---
## Pipeline Workflow
![pipeline](img/week8.jpeg)
1. **Setting up** : Set up logger, load .env, validate database and MinIO connections
2. **Extract from PostgreSQL** : Read car_sales data incrementally from source database
3. **Extract from Google Sheets** : Fetch brand car mapping via Sheets API
4. **Extract from API** : Fetch US states mapping data
5. **Generate Data Profiling Report** : Generate profiling report such as identifying null values
6. **Load to Staging** : Insert extracted records into staging schema
7. **Transform** : Clean and map data based on business requirements — drop invalid state/brand, drop null condition/mmr/odometer, replace unknown color/transmission/interior, map brand_car_id and id_state
8. **Load to Warehouse** : Insert transformed data into warehouse database
9. **Extract from Warehouse** : Read clean data incrementally for modelling
10. **Preprocessing** : Encode categorical features, scale numerical features, split train/test
11. **Modelling** : Train Linear Regression model and evaluate using RMSE, MAE, and R²
12. **Load to MinIO** : Save trained model bundle (model, encoder, scaler) to MinIO
13. **Error Handling** : If a failure occurs at any step, log the error to the ETL log database
---
## Output
![chart](img/act_pred.png)
The chart above compares the actual selling prices of cars with the prices predicted by the Linear Regression model. The red dashed line represents perfect predictions, where the predicted price is exactly the same as the actual price. As shown in the chart, many of the points are located close to this line, suggesting that the model is able to capture the overall relationship between the features and car prices reasonably well.

This is also reflected in the evaluation metrics. The model achieved an R² score of 0.9746, which shows that it is able to capture most of the patterns in car prices within this dataset. In addition, the MAE of $1,007 means that the predicted prices are, on average, around $1,000 away from the actual prices. While the model is not perfect, the results are quite encouraging and provide a good starting point for car price estimation.

