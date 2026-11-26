from airflow.sdk import dag, task
from airflow.operators.trigger_dagrun import TriggerDagRunOperator
from first_dag_orchestrator import first_dag_orchestrator
from second_dag_orchestrator import second_dag_orchestrator

@dag
def parent_orchestrator():
    trigger_first_dag = TriggerDagRunOperator(
        task_id = "trigger_first_dag",
        trigger_dag_id = "first_dag_orchestrator",
        wait_for_completion = True
    )
    
    trigger_second_dag = TriggerDagRunOperator(
        task_id = "trigger_second_dag",
        trigger_dag_id = "second_dag_orchestrator",
        wait_for_completion = True
    )
    
    trigger_first_dag >> trigger_second_dag

parent_orchestrator()
    