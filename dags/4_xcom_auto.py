from airflow.sdk import dag, task

@dag(
    dag_id = "xcom_auto"
)

def xcom_auto():

    @task.python
    def first_task():
        print("Hello from First Task")
        fetched_data = {'data' : [1,2,3,4,5]}
        return fetched_data
    
    @task
    def second_task(data:dict):
        print("Hello from Second Task")
        to_trans = data['data']
        transformed_data = to_trans * 2
        return {'data':transformed_data}
    
    @task
    def third_task(data:dict):
        print("Hello from Third Task")
        load_data = data['data']
        return load_data
    
    First = first_task()
    Second = second_task(First)
    Third = third_task(Second)

xcom_auto()