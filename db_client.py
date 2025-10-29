import psycopg2
from psycopg2.extras import RealDictCursor
from typing import List, Dict, Optional, Any
from settings_module import DatabaseSettings


class DataBaseClient:
    def __init__(self):
        self.settings = DatabaseSettings()
        self.connection = None

    def connect(self):
        try:
            self.connection = psycopg2.connect(host=self.settings.host, port=self.settings.port,
                                               database=self.settings.name,
                                               user=self.settings.user,
                                               password=self.settings.password,
                                               cursor_factory=RealDictCursor)
            print('Успешное подключение')
        except psycopg2.Error as e:
            print(f"Ошибка подключения: {e}")

    def disconnect(self):
        if self.connection:
            self.connection.close()
            print('Подключение закрыто')

    def execute_query(self, query: str, params: tuple = None) -> List[Dict]:
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(query, params)
                return cursor.fetchall()
        except psycopg2.Error as e:
            print(f"Ошибка выполнения запроса: {e}")
            raise

    def execute_command(self, command: str, params: tuple = None) -> int:
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(command, params)
                self.connection.commit()  # Cохранение изменений в базе данных
                return cursor.rowcount  # Возврат количества затронутых строк
        except psycopg2.Error as e:
            self.connection.rollback()  # Отменяет команду, которая вызвала ошибку
            print(f"Ошибка выполнения команды: {e}")
            raise


db_connect = DataBaseClient()
db_connect.connect()
db_connect.disconnect()
