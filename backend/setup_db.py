import sqlite3

# Conexão com o banco
conn = sqlite3.connect("../anin.db")
cursor = conn.cursor()

# Criação das tabelas
cursor.execute("""
CREATE TABLE IF NOT EXISTS parceiros (
    id TEXT PRIMARY KEY,
    nome_parceiro TEXT,
    nivel_certificacao TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    categoria TEXT,
    descricao TEXT,
    especificacoes TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS cursos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    duracao_horas INTEGER,
    descricao TEXT,
    publico_alvo TEXT
)
""")

# Inserindo o parceiro da demo
cursor.execute("""
INSERT OR IGNORE INTO parceiros (id, nome_parceiro, nivel_certificacao)
VALUES ('marcos_seguratech', 'Marcos - SeguraTech', 'Técnico')
""")

conn.commit()
conn.close()

print("✅ Banco anin.db criado com sucesso!")
