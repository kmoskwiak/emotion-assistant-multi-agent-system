import sqlite3

connection = sqlite3.connect('memory.db')
cursor = connection.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS user_details (
    user_id TEXT PRIMARY KEY,
    name TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS emotions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT,
    emotion TEXT,
    somatic_response TEXT,
    FOREIGN KEY(user_id) REFERENCES user_details(user_id)
)
''')

connection.commit()
connection.close()