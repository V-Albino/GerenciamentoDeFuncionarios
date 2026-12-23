import sqlite3

conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()


cursor.execute("""
    CREATE TABLE IF NOT EXISTS funcionarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL
)""")

func = [("Luis",),("Marta",),("Neide",)]

cursor.executemany("INSERT INTO funcionarios (nome) VALUES (?)", func)
conexao.commit()

#cursor.execute("SELECT * FROM funcionarios WHERE nome = 'Marta'")
#print(cursor.fetchall())
conexao.close()