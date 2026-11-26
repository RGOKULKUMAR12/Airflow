from airflow.sdk import dag, task

@dag(
    dag_id = "parallel_condition_tasks"
)

def parallel_condition_tasks():

    @task.python
    def extract_data(**kwargs):
        print("Extracting data.......... ")
        ti = kwargs['ti']
        
        fetched_data = {
            'api_data' : [1,2,3,4,5],
            'db_data': [6,7,8],
            'aws_data' : ["messi", "Kumar" , "Nand"]
            }
        
        ti.xcom_push(key = 'return_val' , value = fetched_data)
    
    @task
    def trans_api_data(**kwargs):
        print("Transforming API data...............")
        ti = kwargs['ti']

        to_trans = ti.xcom_pull(task_ids = 'extract_data' , key = 'return_val')['api_data']
        
        transformed_data = [i*2 for i in to_trans]
        
        ti.xcom_push(key = 'return_val' , value = {'data':transformed_data})
    
    @task
    def trans_db_data(**kwargs):
        print("Transforming DB data................")
        ti = kwargs['ti']
        
        to_trans = ti.xcom_pull(task_ids = 'extract_data' , key = 'return_val')['db_data']
        
        transformed_data = [i*5 for i in to_trans]
        
        ti.xcom_push(key = 'return_val' , value = {'data':transformed_data})
    
    @task
    def trans_aws_data(**kwargs):
        print("Transforming AWS data................")
        ti = kwargs['ti']
        
        to_trans = ti.xcom_pull(task_ids = 'extract_data' , key = 'return_val')['aws_data']
        
        transformed_data = [i.lower() for i in to_trans]
        
        ti.xcom_push(key = 'return_val' , value = {'data':transformed_data})
        
    @task.branch
    def conditional_branch(**kwargs):
        print("Condtional statment...............")
        
        ti = kwargs['ti']
        to_trans = ti.xcom_pull(task_ids = 'trans_aws_data' , key = 'return_val')['data']
        
        for i in to_trans:
            if i == "gokul":
                return 'g_found'
            else:
                return 'no_found'
    
    @task.bash
    def g_found():
        print("Gokul found")
        return 'echo "Gokul is found"'
    
    @task.bash
    def no_found():
        print("Gokul NOT found")
        return 'echo "Gokul not found"'
    
    extract_data = extract_data()
    trans_api_data = trans_api_data()
    trans_db_data = trans_db_data()
    trans_aws_data = trans_aws_data()
    g_found = g_found()
    no_found = no_found()
    
    extract_data >> [trans_api_data,trans_db_data,trans_aws_data] >> conditional_branch() >> [g_found,no_found]
    

parallel_condition_tasks()