import sqlite3

# Conectar ao banco (cria se não existir)
conn = sqlite3.connect("alunos.db")
cursor = conn.cursor()

# Criar tabela
cursor.execute("""
CREATE TABLE IF NOT EXISTS alunos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    idade INTEGER,
    nota REAL
)
""")
conn.commit()


# CREATE
def cadastrar_aluno():
    nome = input("Nome: ")
    idade = int(input("Idade: "))
    nota = float(input("Nota: "))

    cursor.execute("INSERT INTO alunos (nome, idade, nota) VALUES (?, ?, ?)", (nome, idade, nota))
    conn.commit()
    print("Aluno cadastrado com sucesso!")


# READ (listar)
def listar_alunos():
    cursor.execute("SELECT * FROM alunos")
    alunos = cursor.fetchall()

    print("\nLista de Alunos:")
    for aluno in alunos:
        print(f"ID: {aluno[0]} | Nome: {aluno[1]} | Idade: {aluno[2]} | Nota: {aluno[3]}")


# READ (buscar)
def buscar_aluno():
    nome = input("Digite o nome para buscar: ")
    cursor.execute("SELECT * FROM alunos WHERE nome LIKE ?", ('%' + nome + '%',))
    alunos = cursor.fetchall()

    print("\nResultados:")
    for aluno in alunos:
        print(f"ID: {aluno[0]} | Nome: {aluno[1]} | Idade: {aluno[2]} | Nota: {aluno[3]}")


# UPDATE
def atualizar_aluno():
    id_aluno = int(input("ID do aluno: "))
    nome = input("Novo nome: ")
    idade = int(input("Nova idade: "))
    nota = float(input("Nova nota: "))

    cursor.execute("""
    UPDATE alunos
    SET nome = ?, idade = ?, nota = ?
    WHERE id = ?
    """, (nome, idade, nota, id_aluno))

    conn.commit()
    print("Aluno atualizado!")


# DELETE
def deletar_aluno():
    id_aluno = int(input("ID do aluno: "))

    cursor.execute("DELETE FROM alunos WHERE id = ?", (id_aluno,))
    conn.commit()
    print("Aluno removido!")


# MENU
def menu():
    while True:
        print("\n===== SISTEMA DE ALUNOS =====")
        print("1 - Cadastrar aluno")
        print("2 - Listar alunos")
        print("3 - Buscar aluno")
        print("4 - Atualizar aluno")
        print("5 - Deletar aluno")
        print("0 - Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            cadastrar_aluno()
        elif opcao == "2":
            listar_alunos()
        elif opcao == "3":
            buscar_aluno()
        elif opcao == "4":
            atualizar_aluno()
        elif opcao == "5":
            deletar_aluno()
        elif opcao == "0":
            print("Saindo...")
            break
        else:
            print("Opção inválida")


menu()

# Fechar conexão ao sair
conn.close()
