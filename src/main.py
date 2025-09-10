from ETL import ETL_extract
from ETL import ETL_transform

if __name__ == '__main__':
    ETL = ETL_extract()
    dataset_path = ETL.extract_data()
    ETL = ETL_transform()
    df = ETL.load_dataset(dataset_path)
    df = ETL.clean_data(df)


