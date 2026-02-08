from airflow import DAG
from datetime import datetime
from airflow.providers.postgres.operators.postgres import PostgresOperator

default_my_args = {
    'owner': 'PB_Academy',
    'retries': 5
}

with DAG(
    dag_id = 'dag_postgres',
    schedule='@once',
    default_args= default_my_args,
    start_date= datetime(2023, 12, 8)
) as dag:
    task_pg_create = PostgresOperator(
        task_id='task_pg_create',
        postgres_conn_id='postgres_default',
        sql='CREATE TABLE test_1(id SERIAL, date TIMESTAMP);'
    )
    task_pg_insert = PostgresOperator(
        task_id='task_pg_insert',
        postgres_conn_id='postgres_default',
        sql='INSERT INTO test_1 (date) VALUES (localtimestamp);'
    )
    task_pg_create >> task_pg_insert