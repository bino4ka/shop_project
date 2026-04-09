import sqlite3
import os
from logger import logger


DB_PATH = os.path.join('..', '..', 'site', 'shop_site', 'db.sqlite3')

def save_to_django_db(products):
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        for item in products:
            
            cursor.execute("SELECT current_price FROM products_product WHERE title = ?", (item['title'],))
            result = cursor.fetchone()

            if result:
                old_price = result[0]
                
                if float(old_price) != float(item['price']):
                    cursor.execute("""
                        UPDATE products_product 
                        SET old_price = ?, current_price = ?, updated_at = datetime('now')
                        WHERE title = ?
                    """, (old_price, item['price'], item['title']))
            else:
                
                cursor.execute("""
                    INSERT INTO products_product (title, current_price, old_price, url, updated_at)
                    VALUES (?, ?, ?, ?, datetime('now'))
                """, (item['title'], item['price'], None, "http://example.com"))

        conn.commit()
        conn.close()
        logger.info("Данные успешно синхронизированы с базой Django.")
    except Exception as e:
        logger.error(f"Ошибка сохранения в БД Django: {e}")