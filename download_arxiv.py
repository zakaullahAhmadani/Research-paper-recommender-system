import os
from kaggle.api.kaggle_api_extended import KaggleApi

# Point Kaggle API to your kaggle.json
os.environ['KAGGLE_CONFIG_DIR'] = os.path.dirname(os.path.abspath(__file__))

# Authenticate
api = KaggleApi()
api.authenticate()

# Dataset info
dataset = "Cornell-University/arxiv"
download_path = "datasets/arxiv"
os.makedirs(download_path, exist_ok=True)

# Download and unzip
api.dataset_download_files(dataset, path=download_path, unzip=True)

print(f"Dataset downloaded and unzipped to: {download_path}")
