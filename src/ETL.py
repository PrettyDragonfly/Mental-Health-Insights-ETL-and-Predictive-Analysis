import os
import requests
from zipfile import ZipFile
import pandas as pd


class ETL_extract():
    @staticmethod
    def extract_data():

        url = "https://www.kaggle.com/api/v1/datasets/download/safiyafatima/mental-health-x-physical-activity"
        save_path = "./data/mental-health-x-physical-activity.zip"
        extract_path = "./data"

        os.makedirs(os.path.dirname(save_path), exist_ok=True)

        # Download dataset
        response = requests.get(url, allow_redirects=True)
        with open(save_path, "wb") as f:
            f.write(response.content)

        print(f"Dataset downloaded to {save_path}")

        # Unzip
        with ZipFile(save_path, 'r') as zip_ref:
            zip_ref.extractall(extract_path)

        print(f"Dataset extracted to {extract_path}")

        # Zip deletion
        os.remove(save_path)
        print("Zip file removed after extraction")

        # Get CSV and return it
        csv_files = [f for f in os.listdir(extract_path) if f.endswith('.csv')]
        if not csv_files:
            raise FileNotFoundError("No CSV file found in the extracted data")
        csv_path = os.path.join(extract_path, csv_files[0])
        print(f"CSV ready at {csv_path}")

        return csv_path

class ETL_transform():
    """
    Handles the transform step of the ETL pipeline.
    It loads the dataset, cleans it, scales columns if needed,
    and saves the result as a CSV file.
    """
    @staticmethod
    # Load CSV file into a dataframe
    def load_dataset(dataset_path):
        df = pd.read_csv(dataset_path)
        return df

    @staticmethod
    # Remove duplicate rows and clean data if needed
    def clean_data(df):
        df.drop_duplicates(inplace=True)
        df.drop(columns=['Notes'], inplace=True)

        # Check the data
        print(df.info())
        print(df.isnull().sum())
        print(df.head())

        return df

    @staticmethod
    # Normalize the data
    def scale_data(df):
        return df

    @staticmethod
    # Save the transformed dataframe to a csv file
    def save_df(df, path='./data/mental-health-cleaned.csv'):
        df.to_csv(path, index=False)