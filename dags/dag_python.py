from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

default_my_args = {
    'owner': 'PB_Academy',
    'retries': 5,
    'retry_delay': timedelta(minutes=5)
}

def print_param(ti):
    sql = ti.xcom_pull(task_ids = 'get_param', key = 'SQL')
    nosql = ti.xcom_pull(task_ids = 'get_param', key = 'NoSQL')
    print(f"SQL database: {sql} \n NoSQL database: {nosql}")

def get_param(ti):
    ti.xcom_push(key = 'SQL', value = ['MS SQL','PostgreSQL','Oracle'])
    ti.xcom_push(key = 'NoSQL', value = ['MongoDB','Redis','Elasticsearch'])

with DAG(
   dag_id='dag_python',
   default_args= default_my_args,
   description='-',
   start_date= datetime(2023, 12, 8, 8,47),
   schedule='@once'
) as dag:
    task1 = PythonOperator(
        task_id='task_print_param',
        python_callable = print_param,
    )
    task2 = PythonOperator(
        task_id='task_get_param',
        python_callable = get_param
    )
    task2 >> task1