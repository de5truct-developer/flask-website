import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "images.db")

def create_database():
    connect = sqlite3.connect(DB_PATH)
    cursor = connect.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS images (
            name VARCHAR(20) PRIMARY KEY,
            url VARCHAR(300)
        )
    ''')

    connect.commit()
    connect.close()

def get_images():
    connect = sqlite3.connect(DB_PATH)
    cursor = connect.cursor()

    cursor.execute("SELECT * FROM images")
    a = cursor.fetchall()

    connect.close()
    return a

create_database()