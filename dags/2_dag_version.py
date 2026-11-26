from airflow.sdk import dag, task

@dag()

def dag_version():

    @task.python
    def first_task():
        print("Hello from First Task")
    
    @task
    def second_task():
        print("Hello from Second Task")
    
    @task
    def third_task():
        print("Hello from Third Task")
    
    @task
    def version_task():
        print("This version is 2.0")
    
    First = first_task()
    Second = second_task()
    Third = third_task()
    version = version_task()

    First >> Second >> Third >> version

dag_version()