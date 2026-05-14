import pandas as pd
from airflow.sdk import dag, task

@dag
def scopes():

    @task
    def print_message(filepath):

        min_temp = df.value.min()
        max_temp = df.value.max()

        message = f"""
        Min Temperature: {min_temp}
        Max Temperatue: {max_temp}
        """

        print(message)

    filepath = '/opt/airflow/dags/cd12380-demo-01-07/{{ dag.dag_id }}/temperatures.csv'

    df = pd.read_csv(filepath)

    print_message(df)

scopes()