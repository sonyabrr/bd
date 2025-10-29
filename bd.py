import psycopg2
from psycopg2 import sql
import pydantic
import os
from pydantic_settings import BaseSettings


# os.getenv("DB_PASSWORD")
#
#
# try:
#     conn = psycopg2.connect(host="localhost", port=5432, database="mydatabase", user="admin", password="adminpassword")
#     print('Успешное подключение')
#
# except psycopg2.Error as e:
#     print(f"Ошибка подключения: {e}")







# # Использование
# def get_connection():
#     settings = DatabaseSettings()
#
#     conn = psycopg2.connect(
#         host=settings.db_host,
#         port=settings.db_port,
#         database=settings.db_name,
#         user=settings.db_user,
#         password=settings.db_password
#     )
#     return conn
#
#
# # Пример использования
# try:
#     conn = get_connection()
#     cursor = conn.cursor()
#     cursor.execute("SELECT version();")
#     print(f"✅ Подключено: {cursor.fetchone()}")
# except Exception as e:
#     print(f"❌ Ошибка: {e}")
