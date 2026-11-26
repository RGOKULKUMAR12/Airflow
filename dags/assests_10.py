from airflow.sdk import dag, task, asset
from datetime import datetime
import os

@asset(
    schedule="@daily",
    uri='/opt/airflow/logs/data/data_extract.txt',
    name = "Fetch_Data"
)
def Fetch_Data(self):
    
    os.makedirs(os.path.dirname(self.uri), exist_ok=True)
    
    with open(self.uri, 'w') as f:
        f.write(f"Data fetched on {datetime.now()}")
    
    print(f"Data written to the path{self.uri}")