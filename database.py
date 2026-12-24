import sqlite3

def conectar():
    conexao = sqlite3.connect("banco.db")
    conexao.execute("PRAGMA foreign_keys = ON") #Para referenciar outra chave
    return conexao