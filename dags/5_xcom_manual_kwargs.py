from airflow.sdk import dag, task

@dag(
    dag_id = "xcom_kwargs"
)

def xcom_kwargs():

    @task.python
    def first_task(**kwargs):
        print("Hello from First Task")
        ti = kwargs['ti']
        fetched_data = {'data' : [1,2,3,4,5]}
        ti.xcom_push(key = 'return_val' , value = fetched_data)
    
    @task
    def second_task(**kwargs):
        print("Hello from Second Task")
        ti = kwargs['ti']

        to_trans = ti.xcom_pull(task_ids = 'first_task' , key = 'return_val')['data']
        transformed_data = to_trans * 2
        
        ti.xcom_push(key = 'return_val' , value = {'data':transformed_data})
    
    @task
    def third_task(**kwargs):
        print("Hello from Third Task")
        ti = kwargs['ti']
        to_trans = ti.xcom_pull(task_ids = 'second_task' , key = 'return_val')['data']
        return to_trans
    
    First = first_task()
    Second = second_task()
    Third = third_task()
    
    First >> Second >> Third

xcom_kwargs()