import requests
from bs4 import BeautifulSoup
import sqlite3
from datetime import datetime
import time
from urllib.parse import urljoin 

def run_my_parser():
    print("--- ЗАПУСК ГЛУБОКОГО ПАРСИНГА ЖАНРОВ ---")
    conn = sqlite3.connect('products.db')
    cursor = conn.cursor()
    
    
    cursor.execute("DROP TABLE IF EXISTS products")
    cursor.execute('''
        CREATE TABLE products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT, price TEXT, date TEXT, category TEXT
        )
    ''')
    
    base_url = "http://books.toscrape.com/"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    try:
        response = requests.get(base_url, headers=headers)
        response.raise_for_status() 
        soup = BeautifulSoup(response.content, 'html.parser')
        books = soup.find_all('article', class_='product_pod')
    except Exception as e:
        print(f"Ошибка подключения к главной странице: {e}")
        return

    current_date = datetime.now().strftime("%Y-%m-%d %H:%M")

    for book in books:
        title = "Неизвестно"
        try:
            
            title = book.h3.a['title']
            price = book.find('p', class_='price_color').text
            
            
            relative_url = book.h3.a['href']
            
            full_url = urljoin(base_url, relative_url)

            
            book_resp = requests.get(full_url, headers=headers)
            book_soup = BeautifulSoup(book_resp.content, 'html.parser')
            
            
            breadcrumb_list = book_soup.find('ul', class_='breadcrumb')
            
            if breadcrumb_list:
                li_elements = breadcrumb_list.find_all('li')
                if len(li_elements) >= 3:
                    
                    category = li_elements[2].get_text(strip=True)
                else:
                    category = "Default"
            else:
                category = "Unknown"

            
            cursor.execute(
                "INSERT INTO products (title, price, date, category) VALUES (?, ?, ?, ?)",
                (title, price, current_date, category)
            )
            print(f"✅ Успех: {title[:30]}... | Жанр: {category}")
            
            # пауза для вежливости
            time.sleep(0.2)
            
        except Exception as e:
            print(f"❌ Ошибка на книге '{title}': {e}")
            continue
            
    conn.commit()
    conn.close()
    print("\n--- ПАРСИНГ ЗАВЕРШЕН: БАЗА ОБНОВЛЕНА ---")

if __name__ == "__main__":
    run_my_parser()