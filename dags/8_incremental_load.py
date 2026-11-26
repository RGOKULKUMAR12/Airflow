from airflow.sdk import dag, task
from pendulum import datetime,duration
from airflow.timetables.interval import CronDataIntervalTimetable
@dag(
    dag_id = "incremental_load",
    start_date=datetime(2026, 11, 24, tz="Asia/Kolkata"),
    schedule=CronDataIntervalTimetable("@daily" , timezone="Asia/Kolkata"),
    end_date=datetime(2026, 11, 30, tz="Asia/Kolkata"),
    catchup= True,
    is_paused_upon_creation=False
)

def incremental_load():

    @task.python
    def first_task(**kwargs):
        date_interval_start = kwargs['data_interval_start']
        date_interval_end = kwargs['data_interval_end']
        print(f"Fetching from the date {date_interval_start} to {date_interval_end}")
    
    @task.bash
    def second_task():
        return "echo 'Fetching from the date {{data_interval_start}} to {{data_interval_end}}'"
    
    First = first_task()
    Second = second_task()

    First >> Second

incremental_load()