from database import conectar

def ininciar_banco():
    with conectar() as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS funcionarios (
            id_func INTEGER PRIMARY KEY AUTOINCREMENT,
            nome_func TEXT NOT NULL UNIQUE
        )""")   

        con.execute("""
            CREATE TABLE IF NOT EXISTS projetos (
            id_proj TEXT PRIMARY KEY NOT NULL UNIQUE,
            nome_proj TEXT NOT NULL UNIQUE,
            local_proj TEXT NOT NULL
            )""")

        con.execute("""
            CREATE TABLE IF NOT EXISTS funcionario_projeto(
            id_func INTEGER NOT NULL,
            id_proj TEXT NOT NULL,
            horas_trab INTEGER,
            PRIMARY KEY (id_func, id_proj),
            FOREIGN KEY (id_func) REFERENCES funcionarios(id_func),
            FOREIGN KEY (id_proj) REFERENCES projetos(id_proj)
        )""")

def inserir_dados():
    with conectar() as con:
        func = [("Luis",),("Marta",),("Neide",)]
        con.executemany("INSERT OR IGNORE INTO funcionarios (nome_func) VALUES (?)", func)

        projeto = [
            ("A", "Plan. Est.", "RJ"),
            ("B", "Plano Neg.", "SP"),
            ("C", "Map. Processos", "MG")
        ]
        con.executemany("INSERT OR IGNORE INTO projetos (id_proj, nome_proj, local_proj) VALUES (?, ?, ?)",projeto)

        funcionario_projeto = [
            (1, "A", 10),
            (2, "B", 20),
            (1, "B", 15),
            (3, "C", 30)
        ]
        con.executemany("INSERT OR IGNORE INTO funcionario_projeto (id_func, id_proj, horas_trab) VALUES (?, ?, ?)",funcionario_projeto)


def buscar_funcionarios():
    with conectar() as con:
        return con.execute("SELECT * FROM funcionarios").fetchall()

def buscar_projetos():
    with conectar() as con:
        return con.execute("SELECT * FROM projetos").fetchall()

def buscar_horas_funcionario(nome):
    with conectar() as con:
        return con.execute("""
        SELECT funcionarios.nome_func, projetos.nome_proj, funcionario_projeto.horas_trab
        FROM FUNCIONARIO_PROJETO funcionario_projeto
        JOIN FUNCIONARIOS funcionarios ON funcionario_projeto.id_func = funcionarios.id_func
        JOIN PROJETOS projetos ON funcionario_projeto.id_proj = projetos.id_proj
        WHERE funcionarios.nome_func = ?
    """, (nome,)).fetchall()


