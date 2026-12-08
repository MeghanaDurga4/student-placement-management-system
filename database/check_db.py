import sqlite3

connection = sqlite3.connect("placement.db")

cursor = connection.cursor()

cursor.execute("SELECT * FROM applications")

applications = cursor.fetchall()

print(applications)

connection.close()