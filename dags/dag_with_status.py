from airflow.models.dagrun import DagRun
from airflow.decorators import dag, task
from datetime import datetime

default_my_args = {
    'owner': 'PB_Academy',
    'retries': 5
}


@dag(
    dag_id='dag_with_status',
    default_args=default_my_args,
    start_date=datetime(2023, 12, 10),
    schedule='@daily'
)
def calculate_etl():
    @task()
    def get_status_dag():
        dag_id = 'dag_with_status'
        dag_runs = DagRun.find(dag_id=dag_id)
        print(f'Length: {len(dag_runs)}')
        for dag_run in dag_runs:
            if not dag_run.external_trigger:
                print(f'Dag Name {dag_run}\n Dag Status {dag_run.state}')

    @task()
    def success_task():
        4 / 2

    @task()
    def fail_task():
        4 / 0

    success_task()
    fail_task()
    get_status_dag()


my_dag = calculate_etl()