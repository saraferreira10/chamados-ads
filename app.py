from flask import Flask, request
from flasgger import Swagger

app = Flask(__name__)

swagger = Swagger(
    app,
    template={
        "swagger": "2.0",
        "info": {
            "title": "API de chamados",
            "version": "0.1",
            "description": "Projeto da disciplina ADS0021",
        },
    },
)


"""
Variáveis para salvar os dados do chamado
"""
chamados = []
proximo_id = 1

"""
ROTAS da aplicação:
"""


@app.get("/")
def inicio():
    """Rota inicial da aplicação
    ---
    tags:
      - Geral
    responses:
      200:
        description: Retorna mensagem de funcionamento da API
    """
    return {"mensagem": "API funcionando"}


@app.post("/chamados")
def create_chamado():
    """Cadastrar Chamado
    Esta rota cadastra um novo chamado na API
    ---
    tags:
      - Chamados
    parameters:
      - name: dados
        in: body
        required: true
        schema:
          type: object
          required: [titulo, descricao, solicitante, prioridade]
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
    responses:
      201:
        description: Chamado criado com sucesso
    """
    global chamados
    global proximo_id

    dados = request.get_json()

    chamado = {
        "id": proximo_id,
        "titulo": dados.get("titulo"),
        "descricao": dados.get("descricao"),
        "solicitante": dados.get("solicitante"),
        "status": "aberto",
        "prioridade": dados.get("prioridade"),
    }

    chamados.append(chamado)
    proximo_id += 1

    return {"message": "Chamado criado", "chamado": chamado}, 201


@app.get("/chamados")
def read_chamados():
    """Listar Chamados
    Retorna todos os chamados cadastrados em memória
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados retornada com sucesso
        schema:
          type: array
          items:
            type: object
    """
    global chamados
    return chamados, 200


@app.get("/chamados/<int:chamado_id>")
def read_chamado(chamado_id):
    """Consultar Chamado por ID
    Retorna o chamado correspondente ao ID informado
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador único do chamado
    responses:
      200:
        description: Chamado encontrado com sucesso
      404:
        description: Chamado não encontrado
    """
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    return {"message": "Chamado não encontrado"}, 404


@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id):
    """Atualizar Chamado
    Atualiza os campos de um chamado existente preservando o ID
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador único do chamado
      - name: dados
        in: body
        required: true
        schema:
          type: object
          required: [titulo, descricao, solicitante, status, prioridade]
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: Cabo de rede reconectado.
            solicitante:
              type: string
              example: Ana
            status:
              type: string
              example: em andamento
            prioridade:
              type: string
              example: alta
    responses:
      200:
        description: Chamado editado com sucesso
      404:
        description: Chamado não encontrado
    """
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            dados = request.get_json()

            chamado_atualizado = {
                "id": chamado_id,
                "titulo": dados.get("titulo"),
                "descricao": dados.get("descricao"),
                "solicitante": dados.get("solicitante"),
                "status": dados.get("status"),
                "prioridade": dados.get("prioridade"),
            }

            chamados[indice] = chamado_atualizado

            return {"message": "Chamado editado", "chamado": chamado_atualizado}, 200

    return {"message": "Chamado não encontrado"}, 404


@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
    """Excluir Chamado
    Remove um chamado existente pelo ID
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador único do chamado
    responses:
      204:
        description: Chamado removido com sucesso (sem corpo)
      404:
        description: Chamado não encontrado
    """
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            chamados.pop(indice)
            return "", 204

    return {"message": "Chamado não encontrado"}, 404
