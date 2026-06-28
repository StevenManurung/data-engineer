from datetime import datetime, timedelta
from airflow import DAG
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.providers.amazon.aws.hooks.s3 import S3Hook
from airflow.operators.python import PythonOperator

import csv
import logging
from tempfile import NamedTemporaryFile

default_args = {
  'owner' : 'airflow',
  'retries' : 5,
  'retry_delay' : timedelta(minutes=2)
}

def postgres_to_s3(**context):
  # STEP 1 : connect postgres db to airflow
  """Ambil objek tanggal dari dalam context menggunakan tanggal hari ini sampai hari besok
  data_interval_start = context['data_interval_start']
  data_interval_end = context['data_interval_end']"""
  
  # set range data yang ingin diambil
  data_interval_start = '2022-05-01'
  data_interval_end = '2022-05-15'
  
  # Logika strftime Anda di bawah ini sudah 100% BENAR
  ds_nodash = data_interval_start.replace('-', '')
  next_ds_nodash = data_interval_end.replace('-', '')
  
  hook = PostgresHook(postgres_conn_id='localhost_postgres')
  conn = hook.get_conn()
  cursor = conn.cursor()
  
  cursor.execute("select * from test.order where date >= %s and date < %s", (ds_nodash, next_ds_nodash))
  
  # membuat menjadi temp file, yg akan terhapus dalam jangka waktu tertentu
  with NamedTemporaryFile(mode='w', suffix=f'{ds_nodash}') as f:
  # with open(f"dags/get_orders_{ds_nodash}.txt", "w") as f:
    csv_writer = csv.writer(f)
    csv_writer.writerow([i[0] for i in cursor.description])
    csv_writer.writerows(cursor)
    f.flush()
    cursor.close()
    conn.close()
    logging.info("Saved order data in text file : %s", f"dags/get_orders_{ds_nodash}.txt")
  
    # STEP 2 : Upload text file to s3
    s3_hook = S3Hook(aws_conn_id = 'minio_conn')
    s3_hook.load_file(
      filename = f.name,
      key = f'order/{ds_nodash}.txt', # nama file yang akan ada di s3
      bucket_name = 'airflow',
      replace = True
    )
    logging.info("Order file %s has been pushed to S3!", f.name)

with DAG(
  dag_id = 'dag_postgres_with_hook_v04',
  default_args = default_args,
  start_date = datetime(2026, 6, 26),
  schedule = '@daily',
  catchup = False # Tambahan: disarankan agar tidak menjalankan backfill massal saat testing
) as dag: 
  
  task1 = PythonOperator(
    task_id = 'postgres_to_s3',
    python_callable = postgres_to_s3 # Airflow otomatis mengirim context ke sini
  )
  
  task1
