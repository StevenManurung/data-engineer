import pandas as pd

def tranform_to_DataFrame(data):
  # mengubah data yang sudah di-scrape menjadi DataFrame
  df = pd.DataFrame(data)
  return df

def transform_data(data, exchange_rate):
  """mentrasformasikan data menjadi satu fungsi"""
  data['Price_in_pounds'] = data['Price'].replace('£','', regex=True).astype(float)
  
  # tranformasi exchange rate  1 pound = 20000 IDR
  data['Price_in_idr'] = (data['Price_in_pounds'] * exchange_rate).astype(int)
  
  # transformasi rating
  rating_mapping = {
    'One': 1,
    'Two': 2,
    'Three': 3,
    'Four': 4,
    'Five': 5
  }
  data['Rating'] = data['Rating'].map(rating_mapping).fillna(0).astype(int)
  
  # menghapus kolom redundan
  # karna akan menggunakan price_in_idr dan price_in_pounds
  data = data.drop(columns=['Price'])
  
  # transormasi tipe data
  data['Title'] = data['Title'].astype(str)
  data['Availability'] = data['Availability'].astype(str)
  
  return data