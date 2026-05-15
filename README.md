
# Sistema de Cadastro de Alunos com SQLite

Este projeto foi desenvolvido em Python utilizando a biblioteca nativa `sqlite3`, com o objetivo de criar um sistema simples de gerenciamento de alunos através das operações básicas de um CRUD (Create, Read, Update e Delete).

O sistema permite:

* Cadastrar alunos
* Listar alunos cadastrados
* Buscar alunos pelo nome
* Atualizar dados dos alunos
* Remover alunos do banco de dados

## Tecnologias Utilizadas

* Python 3
* SQLite
* Biblioteca `sqlite3`

## Funcionamento do Código

O programa inicia realizando a conexão com o banco de dados `alunos.db`. Caso o banco não exista, ele é criado automaticamente.

```python
conn = sqlite3.connect("alunos.db")
cursor = conn.cursor()
```

Em seguida, o sistema cria a tabela `alunos` utilizando o comando SQL `CREATE TABLE IF NOT EXISTS`, garantindo que a tabela só será criada caso ainda não exista.

A tabela possui os seguintes campos:

* `id` → Identificador único do aluno
* `nome` → Nome do aluno
* `idade` → Idade do aluno
* `nota` → Nota do aluno

---

## Operações CRUD

### CREATE – Cadastro de alunos

A função `cadastrar_aluno()` coleta os dados digitados pelo usuário e insere as informações no banco de dados utilizando o comando SQL `INSERT INTO`.

---

### READ – Leitura de dados

O sistema possui duas formas de leitura:

* `listar_alunos()` → Exibe todos os alunos cadastrados.
* `buscar_aluno()` → Realiza busca por nome utilizando o operador `LIKE`.

---

### UPDATE – Atualização de dados

A função `atualizar_aluno()` permite modificar os dados de um aluno existente através do `id`.

O comando SQL utilizado é o `UPDATE`.

---

### DELETE – Remoção de dados

A função `deletar_aluno()` remove um aluno do banco utilizando o comando SQL `DELETE`.

---

## Menu Interativo

O sistema funciona através de um menu interativo em loop (`while True`), permitindo ao usuário escolher qual operação deseja executar.

```python
1 - Cadastrar aluno
2 - Listar alunos
3 - Buscar aluno
4 - Atualizar aluno
5 - Deletar aluno
0 - Sair
```

---

## Objetivo do Projeto

O principal objetivo deste projeto é demonstrar a integração entre Python e banco de dados SQLite, aplicando conceitos de persistência de dados e operações CRUD em aplicações de terminal.

---

# Integrantes do Grupo

* Leonardo Fernandes da Silva — 202503104026
* João Gabriel Teixeira — 202502518269
* Leonardo Muniz Alves — 202407187188
* Bruno Conceição — 202502367848
* Kaio Côrtes do Valle — 202502281943
