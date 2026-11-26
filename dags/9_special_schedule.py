from airflow.sdk import dag, task
from pendulum import datetime
from airflow.timetables.events import EventsTimetable

spcl_date = EventsTimetable(event_dates=[
    datetime(2026,11,1),
    datetime(2026,11,5),
    datetime(2026,11,12),
    datetime(2026,11,26),
    datetime(2026,9,12)
])

@dag(
    schedule= spcl_date,
    start_date= datetime(2026,1,1),
    #catchup = True,
    is_paused_upon_creation= False    
)

def special_schedule():

    @task.python
    def first_task(**kwargs):
        spcl_dates = kwargs['logical_date']
        print(f"Dag will run on these dates {spcl_dates}")
    
    @task.bash
    def second_task():
        return "echo 'Dag will run on these dates {{logical_date}}'"
        
    First = first_task()
    Second = second_task()

    First >> Second

special_schedule()