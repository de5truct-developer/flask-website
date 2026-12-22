import sqlite3

def create_database():
        connect = sqlite3.connect("users.db")
        cursor = connect.cursor()
        cursor.execute('''
                CREATE TABLE Users (
                LOGIN VARCHAR(20) PRIMARY KEY,
                PASSWORD VARCHAR(20)
                )
        ''')
def create_table_tasks():
        connect = sqlite3.connect("users.db")
        cursor = connect.cursor()
        cursor.execute('''
                CREATE TABLE Tasks (
                NAME VARCHAR(20) PRIMARY KEY,
                DESCRITION VARCHAR(20),

                USER_LOGIN REFERENCES Users(LOGIN)
                )
        ''')

create_table_tasks()
