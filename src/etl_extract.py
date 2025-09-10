import os
import requests
from zipfile import ZipFile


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