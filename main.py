from extract import extract_data
from transform import transform_data
from load import load_data

def etl_pipeline():
    print("Starting ETL pipeline")

    extracted = extract_data()
    transformed = transform_data(extracted)
    load_data(transformed)

    print("Pipeline finished successfully")

if __name__ == "__main__":
    etl_pipeline()
