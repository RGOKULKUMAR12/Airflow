from airflow.sdk import dag, task

@dag(
    dag_id = "first_dag"
)

def first_dag():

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

first_dag()