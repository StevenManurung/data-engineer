import time
import pandas as pd
import requests

from bs4 import BeautifulSoup
from transform import transform_data, tranform_to_DataFrame
from load import export_to_csv

HEADERS = {
  "User-Agent": (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
  )
}

def fetching_content(url):
  # mengambil konten html dari URL yang diberikan
  session = requests.Session()
  response = session.get(url, headers=HEADERS)
  try:
    response.raise_for_status()
    return response.content
  except requests.exceptions.RequestException as e:
    print(f"Terjadi kesalahan ketika melakukan request terhadap {url}: {e}")
    return None

def extract_book_data(article):
  # mengambil data buku berupa judul, harga, ketersediaan, dan rating dari artikel
  book_title = article.find('h3').find('a')['title']
  product_element = article.find('div', class_='product_price')
  book_price = product_element.find('p', class_= 'price_color').text
  book_availability = product_element.find('p', class_= 'instock availability')
  available = 'Available' if book_availability else 'Not Available'
  
  rating_element = article.find('p', class_='star-rating')
  rating = rating_element['class'][1] if rating_element else 'No rating'
  
  books = {
    'Title' : book_title,
    'Price' : book_price, # £51.77 -> 51.77 (int) -> 51.77 * 10000
    'Availability' : available,
    'Rating' : rating # one -> 1
  }
  
  return books

def scrape_books(base_url, start_page=1, delay = 2):
  data = []
  page_number = start_page
  
  while True:
    url = base_url.format(page_number)
    print(f"Scrapping Halaman: {url}")
    
    content = fetching_content(url) # mengambil semua konten dari halaman
    if content:
      soup = BeautifulSoup(content, 'html.parser') # mengubah konten kode HTML menjadi objek BeautifulSoup
      articles_element = soup.find_all('article', class_='product_pod') # mencari semua elemen artikel dengan class 'product_pod'
      for article in articles_element:
        book = extract_book_data(article)
        data.append(book)
        
      next_button = soup.find('li', class_='next')
      if next_button:
        page_number += 1
        time.sleep(delay) # delay sebelum halaman berikutnya
      else:
        break
    else:
      break
  return data
    
def main():
  # Fungsi keseluruhan proses scraping hingga menyimpannya
  BASE_URL = 'https://books.toscrape.com/catalogue/page-{}.html'
  all_books_data = scrape_books(BASE_URL)
  if all_books_data:
    df = tranform_to_DataFrame(all_books_data) # mengubah variabel all_books_data menjadi DataFrame
    df = transform_data(df, 20000) # mentranformasikan data dengan mengubah harga menjadi integer dan rating menjadi angka
    export_to_csv(df, 'books_data') # menyimpan data ke dalam file CSV
  else:
    print("Tidak ada data yang ditemukan.")
  
if __name__ == "__main__":
  main()