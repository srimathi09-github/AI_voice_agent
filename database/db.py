import sqlite3

connection = sqlite3.connect("appointments.db", check_same_thread=False)

cursor = connection.cursor()