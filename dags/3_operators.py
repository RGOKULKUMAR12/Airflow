from airflow.sdk import dag, task
from airflow.operators.bash import BashOperator

@dag(
    dag_id = "operators"
)

def operators():

    @task.python
    def first_task():
        print("Hello from First Task")
    
    @task
    def second_task():
        print("Hello from Second Task")
    
    @task
    def third_task():
        print("Hello from Third Task")

    @task.bash
    def operat():
        return "echo https://airflow.apache.org"

    bash_task = BashOperator(
        task_id = "bash_task",
        bash_command = "echo https://airflow.apache.org"
    )

    First = first_task()
    Second = second_task()
    Third = third_task()
    operat = operat()

    First >> Second >> Third >> operat >> bash_task

operators()