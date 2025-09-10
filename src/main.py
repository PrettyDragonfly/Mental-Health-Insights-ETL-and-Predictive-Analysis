from etl_extract import ETL_extract


if __name__ == '__main__':
    ETL = ETL_extract()
    dataset_path = ETL.extract_data()


