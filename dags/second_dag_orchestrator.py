from airflow.sdk import dag, task
from datetime import datetime
import os

@dag
def second_dag_orchestrator():

    @task.python
    def first_task():
        
        print("Hello from First Task")
    
    @task
    def second_task():
        print("Hello from Second Task")
    
    @task
    def third_task():
        os.makedirs(os.path.dirname("/opt/airflow/logs/data"), exist_ok=True)
            
        with open("/opt/airflow/logs/data/output_3.txt", 'w') as f:
            f.write(f"Data fetched on {datetime.now()}")
            
        print(f"Data written to the path{"/opt/airflow/logs/data"}")
    
    First = first_task()
    Second = second_task()
    Third = third_task()

    First >> Second >> Third

second_dag_orchestrator()