from site.product_parser import parse_products
from database import save_to_django_db  
from logger import logger
import time

BASE_URL = "https://books.toscrape.com/"

def main():
    logger.info("Запуск процесса мониторинга...")
    
    # парсим данные
    books_data = parse_products(BASE_URL)
    
    if books_data:
        # сохраняем напрямую в базу Django
        save_to_django_db(books_data)
        logger.info("Цикл мониторинга завершен успешно.")
    else:
        logger.warning("Не удалось получить данные для сохранения.")

if __name__ == "__main__":
    main()