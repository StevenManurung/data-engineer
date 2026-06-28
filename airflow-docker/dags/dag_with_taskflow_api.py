from airflow.decorators import dag, task
from datetime import datetime, timedelta

default_args = {
  'owner' : 'steven',
  'retries' : 5,
  'retry_delay' : timedelta(minutes=5)
}

@dag(
  dag_id = 'dag_with_taskflow_v4.2',
  default_args = default_args,
  start_date = datetime(2026, 6, 14),
  schedule = '@daily',
  catchup = False
)
def hello_world_etl():
    @task(multiple_outputs = True)
    def get_name():
        return {
          'first_name': 'Steven',
          'last_name': 'Manurung'
        }

    @task()
    def get_age():
        return 23
  
    @task()
    def greet(first_name, last_name, age):
        print(f"My name is {first_name} {last_name} and i'm {age} years old!!")
  
    # Menghubungkan dependensi task
    name = get_name()
    age = get_age()
    greet(first_name=name['first_name'], last_name=name['last_name'], age=age)
  
greet_dag = hello_world_etl()