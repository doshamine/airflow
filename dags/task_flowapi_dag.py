from datetime import datetime
from airflow.decorators import dag, task

default_my_args = {
    'owner': 'PB_Academy',
    'retries': 5
}


@dag(
    dag_id='taskflow_api_dag',
    default_args=default_my_args,
    start_date=datetime(2023, 12, 10),
    schedule='@daily'
)
def calculate_etl():
    @task(multiple_outputs=True)
    def get_numbers():
        return {
            'number_1': 21,
            'number_2': 99
        }

    @task
    def calculate(number_1, number_2):
        print(number_1 + number_2)

    dicts = get_numbers()
    calculate(dicts['number_1'], dicts['number_2'])


my_dag = calculate_etl()