#DBManager.py
import sqlite3
from tablas import tablas

class DBManager:
    def __init__(self):
        self.connection = sqlite3.connect("basededatos.db", check_same_thread=False)
        self.connection.row_factory = sqlite3.Row
        self.cursor = self.connection.cursor()
        self.initDB()

    def initDB(self):
        for tabla in tablas:
            self.cursor.execute(tabla)
        self.connection.commit()

manager = DBManager()