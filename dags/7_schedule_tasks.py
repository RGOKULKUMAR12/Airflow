from airflow.sdk import dag, task
from pendulum import datetime,duration
#from airflow.timetables.trigger import CronTriggerTimetable
from airflow.timetables.trigger import DeltaTriggerTimetable
@dag(
    dag_id = "schedule_dag",
    start_date=datetime(2026, 11, 24, tz="Asia/Kolkata"),
    # 1. presets
    # schedule = "@daily",
    # 2. Cron Syntax
    # schedule = CronTriggerTimetable("0 16 * * MON-FRI",timezone="Asia/Kolkata"),
    # 3. Delta Trigger
    schedule= DeltaTriggerTimetable(duration(days = 3)),
    catchup= True,
    is_paused_upon_creation=False
)

def schedule_dag():

    @task.python
    def first_task():
        
        print("Hello from First Task")
    
    @task
    def second_task():
        print("Hello from Second Task")
    
    @task
    def third_task():
        print("Hello from Third Task")
    
    First = first_task()
    Second = second_task()
    Third = third_task()

    First >> Second >> Third

schedule_dag()