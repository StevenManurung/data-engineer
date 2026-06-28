from airflow import DAG
from airflow.providers.amazon.aws.sensors.s3 import S3KeySensor
from datetime import datetime, timedelta

# PERBAIKAN: Nama parameter retries dan retry_delay yang benar
default_args = {
  'owner': 'airflow',
  'retries': 5,
  'retry_delay': timedelta(minutes=2)
}

with DAG(
  dag_id='dag_with_minio_s3_v01.2',
  default_args=default_args,
  start_date=datetime(2026, 6, 25), # Menyesuaikan tanggal kemarin agar langsung aktif
  schedule='@daily',
  catchup=False # Tambahan: disarankan agar Airflow tidak mengeksekusi ulang hari-hari yang lalu jika start_date di masa lampau
) as dag:
  
  task1 = S3KeySensor(
    task_id='sensor_minio_s3',
    bucket_name='airflow',
    bucket_key='data.csv',
    aws_conn_id='minio_conn',
    mode='poke',
    poke_interval=5,
    timeout=300
  )
  
  task1
