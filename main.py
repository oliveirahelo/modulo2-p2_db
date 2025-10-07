import sqlite3

# Conexão com o banco
conn = sqlite3.connect("biblioteca.db")
cursor = conn.cursor()

# 1 - CREATE: Criação das tabelas
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS alunos (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     nome TEXT NOT NULL,
#     idade INTEGER,
#     email TEXT NOT NULL
               
# )
# """)



# Inserir um alunos
# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?,?,?)",("Machado de Assis",17," assismachado37@gmail.com"))
# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?,?,?)",("Clarice Souza", 16,"claricesou09@gmail.com"))
# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?,?,?)",("Heloisa Oliveira",17,"oliveirahelo17@gmail.com"))
# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?,?,?)",("Lucas Santos", 18, "lucassantos22@gmail.com"))
# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?,?,?)",("José de Alencar",16,"alencar60@gmail.com"))
# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?,?,?)",("Denise Rosa",18,"Drosa18@gmail.com"))


#UPDATE atualizar registros
# cursor.execute("UPDATE alunos SET nome = 'Machado de Assis' WHERE id = 1")
# cursor.execute("UPDATE alunos SET nome = 'maria silva' WHERE id = 6")


#SELECT: listar todos
# cursor.execute("SELECT * FROM alunos")
# print(cursor.fetchall())

#Buscar por id
# cursor.execute("SELECT * FROM alunos wHERE id = 5")
# print(cursor.fetchall())

#DELETE: Remover registro
# cursor.execute("DELETE FROM alunos WHERE id = 5")






# Salvar mudanças    
conn.commit()
conn.close()