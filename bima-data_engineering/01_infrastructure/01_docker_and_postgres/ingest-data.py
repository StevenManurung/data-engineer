#!/usr/bin/env python
# coding: utf-8

import pandas as pd
from sqlalchemy import create_engine
from time import time
import argparse # library untuk prorgam menerima parameter
import os

def main(params):
    host = params.host
    user = params.user
    password = params.password
    port = params.port
    dbname = params.dbname
    url = params.url
    table_name = params.table_name
    
    # convert dataset
    if url.endswith('.csv.gz'):
        csv_name = 'output.csv.gz'
    else:
        csv_name = 'output.csv'
        
    # download dataset
    os.system(f'wget {url} -0 {csv_name}')

    # format URL : 'postgresql://username:password@host:port/database'
    engine = create_engine(f'postgresql://{user}:{password}@{host}:{port}/{dbname}')

    # STEP 1: reset iterator
    df_iter = pd.read_csv(csv_name, iterator=True, chunksize=10000, index_col=0)

    # STEP 2: ambil chunk pertama dan bersihkan nama kolom
    df_first = next(df_iter)
    df_first.columns = df_first.columns.str.strip()  # hapus spasi di semua nama kolom

    # STEP 3: hapus tabel lama dan buat ulang dengan nama kolom yang bersih
    df_first.head(n=0).to_sql(name=table_name, con=engine, if_exists='replace', index=False)
    print("Tabel berhasil dibuat ulang dengan kolom:", df_first.columns.tolist())

    # STEP 4: reset iterator lagi agar chunk pertama ikut masuk sebanyak 10000 baris (kecuali 1 baris yaitu nama kolom)
    # karena baris pertama terlah diganti dengan nama kolom yang benar (tanpa white space)
    df_iter = pd.read_csv(csv_name, iterator=True, chunksize=10000, index_col=0)

    # STEP 5: loop semua chunk
    while True:
        try:
            t_start = time()
            df = next(df_iter)

            # bersihkan spasi nama kolom setiap chunk
            df.columns = df.columns.str.strip()

            # konversi datetime
            df['tpep_pickup_datetime'] = pd.to_datetime(df['tpep_pickup_datetime'].str.strip(), format='mixed')
            df['tpep_dropoff_datetime'] = pd.to_datetime(df['tpep_dropoff_datetime'].str.strip(), format='mixed')

            df.to_sql(name='yellow_taxi', con=engine, if_exists='append', index=False)

            t_end = time()
            print('Inserted another chunk, took %.3f second' % (t_end - t_start))

        except StopIteration:
            print("All of the chunk already entered!")
            break

if __name__ == '__main__':
    # membuat parser
    parser = argparse.ArgumentParser(description='Ingest CSV data to Postgres')
    # mendaftarkan parameter yang bisa diterima
    parser.add_argument('--host',       required=True, help='hostname for postgres')
    parser.add_argument('--user',       required=True, help='username for postgres')
    parser.add_argument('--password',   required=True, help='password for postgres')
    parser.add_argument('--port',       required=True, help='port for postgres')
    parser.add_argument('--dbname',     required=True, help='database name')
    parser.add_argument('--url',        required=True, help='raw url data')
    parser.add_argument('--table_name', required=True, help='table name')
    
    args = parser.parse_args()
    
    main(args)    
