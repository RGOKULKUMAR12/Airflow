from airflow.sdk import dag, task, asset
from datetime import datetime
from assests_10 import Fetch_Data
import os

@asset(
    schedule=Fetch_Data,
    uri='/opt/airflow/logs/data/processed_data.txt',
    name = "processed_Data",
    is_paused_upon_creation=False
)
def processed_data(self):
    
    os.makedirs(os.path.dirname(self.uri), exist_ok=True)
    
    with open(self.uri, 'w') as f:
        f.write(f"Data procesed on {datetime.now()}")
    
    print(f"Data procesed to the path{self.uri}")