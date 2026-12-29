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


from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic import BaseModel
from typing import Optional
import secrets
import os


app = FastAPI(
    title="API de Livros",
    description="API para gerenciamento de livros",
    version="1.0.0",
    contact={
        "name": "Anderson M.",
        "email": "anderson.m@example.com"
       }
)

MEU_USUARIO = "admin"
MINHA_SENHA = "admin"

security = HTTPBasic()

meus_livros = {}

# Modelo dos livros
class Livro(BaseModel):
    nome_livro: str
    autor_livro: str
    ano_livro: int

def autenticar_meu_usuario(credentials: HTTPBasicCredentials = Depends(security)):
    is_username_correct = secrets.compare_digest(credentials.username, MEU_USUARIO)
    is_password_correct = secrets.compare_digest(credentials.password, MINHA_SENHA)

    if not (is_username_correct and is_password_correct):
        raise HTTPException(
            status_code=401,
            detail="Usuário ou senha incorretos",
            headers={"WWW-Authenticate": "Basic"},
        )

@app.get("/")
def hello_world():
    return {"Hello": "World!"}

# GET - Consultar todos os livros
@app.get("/livros")
def get_livros(page: int = 1, limit: int = 10, credentials: HTTPBasicCredentials = Depends(autenticar_meu_usuario)):
    if page < 1 or limit < 1:
        raise HTTPException(status_code=400, detail="Página e limite devem ser maiores que zero.")

    if not meus_livros:
        raise HTTPException(status_code=404, detail="Nenhum livro encontrado.")

    start = (page - 1) * limit
    end = start + limit

    livros_paginados = [
        {"id": id_livro, "nome_livro": livro_data["nome_livro"], "autor_livro": livro_data["autor_livro"], "ano_livro": livro_data["ano_livro"]}
        for id_livro, livro_data in list(meus_livros.items())[start:end]
    ]

    return {
        "page": page,
        "limit": limit,
        "total": len(meus_livros),
        "livros": livros_paginados
    }


# POST - Adicionar um livro
@app.post("/adiciona")
def post_livros(id_livro: int, livro: Livro, credentials: HTTPBasicCredentials = Depends(autenticar_meu_usuario)):

    if id_livro in meus_livros:
        raise HTTPException(status_code=400, detail="Esse livro já existe, meu parceiro!")
    else:
        meus_livros[id_livro] = livro.dict()

    return {"message": "O livro foi criado com sucesso!"}


# PUT - Atualizar um livro
@app.put("/atualiza/{id_livro}")
def put_livros(id_livro: int, livro: Livro, credentials: HTTPBasicCredentials = Depends(autenticar_meu_usuario)):
    meu_livro = meus_livros.get(id_livro)

    if not meu_livro:
        raise HTTPException(status_code=404, detail="Esse livro não foi encontrado!")
    else:
        meus_livros[id_livro] = livro.dict()

    return {"message": "As informações do seu livro foram atualizadas com sucesso!"}


# DELETE - Deletar um livro
@app.delete("/deletar/{id_livro}")
def delete_livro(id_livro: int, credentials: HTTPBasicCredentials = Depends(autenticar_meu_usuario)):

    if id_livro not in meus_livros:
        raise HTTPException(status_code=404,detail="Esse livro não foi encontrado!")

    del meus_livros[id_livro]

    return {"message": "Seu livro foi deletado com sucesso!"}

# Documenração Swagger: Documentar os endpoints da API