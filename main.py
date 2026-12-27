# API de Livros

# Get, Post, Put, Delete

# Post - Adicionar novos livros (Create)
# Get - Buscar os dados dos livros (Read)
# Put - Atualizar informações dos livros (Update)
# Delete - Deletar informações dos livros (Delete)

# CRUD

# Create
# Read
# Update
# Delete

# Acessar Endpoint

# Path ou Rota são a mesma coisa
# Query strings


from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI(
    title="API de Livros",
    description="API para gerenciamento de livros",
    version="1.0.0",
    contact={
        "name": "Anderson M.",
        "email": "anderson.m@example.com"
       }
)

meus_livros = {}

# Modelo dos livros
class Livro(BaseModel):
    nome_livro: str
    autor_livro: str
    ano_livro: int

@app.get("/")
def hello_worlde():
    return {"Hello": "World!"}

# GET - Consultar todos os livros
@app.get("/livros")
def get_livros():
    if not meus_livros:
        return {"message": "Não existe nenhum livro!"}
    else:
        return {"livros": meus_livros}


# POST - Adicionar um livro
@app.post("/adiciona")
def post_livros(id_livro: int, livro: Livro):

    if id_livro in meus_livros:
        raise HTTPException(status_code=400, detail="Esse livro já existe, meu parceiro!")
    else:
        meus_livros[id_livro] = livro.dict()

    return {"message": "O livro foi criado com sucesso!"}


# PUT - Atualizar um livro
@app.put("/atualiza/{id_livro}")
def put_livros(id_livro: int, livro: Livro):
    meu_livro = meus_livros.get(id_livro)

    if not meu_livro:
        raise HTTPException(status_code=404, detail="Esse livro não foi encontrado!")
    else:
        meu_livro[id_livro] = livro.dict()

    return {"message": "As informações do seu livro foram atualizadas com sucesso!"}


# DELETE - Deletar um livro
@app.delete("/deletar/{id_livro}")
def delete_livro(id_livro: int):

    if id_livro not in meus_livros:
        raise HTTPException(status_code=404,detail="Esse livro não foi encontrado!")

    del meus_livros[id_livro]

    return {"message": "Seu livro foi deletado com sucesso!"}

# Documenração Swagger: Documentar os endpoints da API