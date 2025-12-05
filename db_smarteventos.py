import sqlite3 as sql

# Conectar ao banco de dados (ou criar se não existir)
con = sql.connect('db_smarteventos.db')
cur = con.cursor()

# Criar a tabela 'tb_clientes'
cur.execute('DROP TABLE IF EXISTS tb_clientes')

sql_clientes = '''
CREATE TABLE tb_clientes (
    id_clientes INTEGER PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(45) NOT NULL,
    data_nasc DATE,
    tel_cel VARCHAR(15) NOT NULL,
    email VARCHAR(45) NOT NULL
)
'''
cur.execute(sql_clientes)

# Criar a tabela 'tb_fornecedores'
cur.execute('DROP TABLE IF EXISTS tb_fornecedores')

sql_fornecedores = '''
CREATE TABLE tb_fornecedores (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(45) NOT NULL,
    email VARCHAR(45) NOT NULL
)
'''
cur.execute(sql_fornecedores)

con.commit()
con.close()
