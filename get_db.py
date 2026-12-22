import sqlite3

DB_PATH = "users.db"

def get_users():
    connect = sqlite3.connect(DB_PATH)

    cursor = connect.cursor()
    cursor.execute("SELECT * FROM users")

    users = cursor.fetchall()

    connect.close()

    return users
def get_tasks():
    connect = sqlite3.connect(DB_PATH)

    cursor = connect.cursor()
    cursor.execute("SELECT * FROM tasks")

    users = cursor.fetchall()

    connect.close()

    return users
def check_user(login,password):
    connect = sqlite3.connect(DB_PATH)

    cursor = connect.cursor()
    cursor.execute("SELECT * FROM users WHERE LOGIN = ? AND PASSWORD = ?", (login,password))
    
    users = cursor.fetchall()
    if(users == []):
        return []
    else:
        return users
    connect.close()

    return users
def add_note(note_name,note_desc,note_user):
    connect = sqlite3.connect(DB_PATH)

    cursor = connect.cursor()
    cursor.execute("INSERT INTO TASKS(NAME, DESCRITION, USER_LOGIN) VALUES(?,?,?)", (note_name,note_desc,note_user))
    
    connect.commit()
    connect.close()
