from datetime import datetime, timedelta
from airflow import DAG
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator

# Define default arguments for the pipeline
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# Instantiate the DAG
with DAG(
    dag_id='postgres_operator_example_v03',
    default_args=default_args,
    description='A simple DAG interacting with PostgreSQL',
    schedule='@daily',
    start_date=datetime(2026, 6, 23),
    catchup=False,
) as dag:

    # Task 1: Create a table if it does not exist
    # buat table users pada schema test
    create_table = SQLExecuteQueryOperator(
      task_id='create_table_task',
      conn_id='localhost_postgres',  # Matches the Connection Id created in the UI
      sql="""
          CREATE TABLE IF NOT EXISTS test.users (
            id SERIAL PRIMARY KEY,
            username VARCHAR(50) NOT NULL,
            email VARCHAR(50) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
      """,
    )
    
    # insert data username, email ke tabel users yang ada pada schema test
    insert_table = SQLExecuteQueryOperator(
      task_id = 'insert_row_task',
      conn_id = 'localhost_postgres',
      sql = """
        INSERT INTO test.users (username, email)
        VALUES ('Steven Manurung', 'steven.mnrg43@gmail.com')
        ON CONFLICT DO NOTHING
      """,
    )
    
    create_table >> insert_table
