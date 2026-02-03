import sqlite3

conn = sqlite3.connect("../database/dados.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM pessoas")

linhas = cursor.fetchall()

for linha in linhas:
    print(linha)

conn.close()