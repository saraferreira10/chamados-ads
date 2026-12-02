# API de Chamados de Suporte

## 1. Estudante
Sara Ferreira de Araújo

## 2. Objetivo do Projeto
Desenvolver uma API RESTful para gerenciamento de chamados de suporte em memória utilizando Python, Flask, Flasgger (Swagger UI) e o gerenciador de dependências `uv`, evoluindo incrementalmente a cada semana da disciplina ADS0021.

## 3. Como Instalar as Dependências
Certifique-se de ter o `uv` instalado em seu ambiente e execute o comando abaixo na raiz do projeto:

```bash
uv sync --locked
```

## 4. Como Executar a Aplicação
Para iniciar o servidor da aplicação (incluindo ambientes como o GitHub Codespaces), execute:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## 5. Documentação Interativa (Swagger / Flasgger)
Com o servidor em execução, a documentação interativa e a especificação da API podem ser acessadas pelos seguintes endereços:

- **Swagger UI (Interface para testes):** `http://localhost:5000/apidocs/`
- **Especificação JSON (Swagger 2.0):** `http://localhost:5000/apispec_1.json`

## 6. Como Acessar as Rotas e Respostas Esperadas

Com o servidor em execução, utilize a Swagger UI (`/apidocs/`) ou o terminal para testar os endpoints:

### Semana 01
- **Rota Inicial (`GET /`)**
  - **Comando:** `curl -i http://localhost:5000/`
  - **Resposta esperada:** Status `200 OK`, cabeçalho `Content-Type: application/json` e o corpo:
    ```json
    {
      "mensagem": "API funcionando"
    }
    ```

### Semana 02
- **Listar Chamados (`GET /chamados`)**
  - **Comando:** `curl -i http://localhost:5000/chamados`
  - **Resposta esperada:** Status `200 OK` e um array JSON contendo os chamados cadastrados (ou `[]` se estiver vazio).

- **Consultar Chamado por ID (`GET /chamados/{id}`)**
  - **Comando:** `curl -i http://localhost:5000/chamados/1`
  - **Resposta esperada:** Status `200 OK` com os dados do chamado correspondente, ou `404 Not Found` contendo `{"message": "Chamado não encontrado"}` caso o ID não exista.

- **Cadastrar Chamado (`POST /chamados`)**
  - **Comando (exemplo via terminal):**
    ```bash
    curl -i -X POST http://localhost:5000/chamados \
      -H "Content-Type: application/json" \
      -d "{\"titulo\": \"Impressora sem conexão\", \"descricao\": \"A impressora do laboratório não aparece na rede.\", \"solicitante\": \"Ana\", \"prioridade\": \"media\"}"
    ```
  - **Corpo enviado (JSON):**
    ```json
    {
      "titulo": "Impressora sem conexão",
      "descricao": "A impressora do laboratório não aparece na rede.",
      "solicitante": "Ana",
      "prioridade": "media"
    }
    ```
  - **Resposta esperada:** Status `201 Created` contendo a mensagem de confirmação e o chamado criado com o ID gerado e o status inicial `"aberto"`.

### Semana 03
- **Atualizar Chamado (`PUT /chamados/{id}`)**
  - **Comando (exemplo via terminal):**
    ```bash
    curl -i -X PUT http://localhost:5000/chamados/1 \
      -H "Content-Type: application/json" \
      -d "{\"titulo\": \"Impressora sem conexão\", \"descricao\": \"Cabo de rede reconectado.\", \"solicitante\": \"Ana\", \"status\": \"em andamento\", \"prioridade\": \"alta\"}"
    ```
  - **Corpo enviado (JSON):**
    ```json
    {
      "titulo": "Impressora sem conexão",
      "descricao": "Cabo de rede reconectado.",
      "solicitante": "Ana",
      "status": "em andamento",
      "prioridade": "alta"
    }
    ```
  - **Resposta esperada:** Status `200 OK` contendo a mensagem de edição e o chamado atualizado mantendo o mesmo ID, ou `404 Not Found` caso o ID não exista.

- **Excluir Chamado (`DELETE /chamados/{id}`)**
  - **Comando:** `curl -i -X DELETE http://localhost:5000/chamados/1`
  - **Resposta esperada:** Status `204 No Content` (sem corpo na resposta), ou `404 Not Found` caso o ID não exista.

## 7. Testes Manuais
Os cenários de testes manuais executados pela interface Swagger UI na Semana 03 estão documentados detalhadamente no arquivo [`TESTES.md`](./TESTES.md).

## 8. Checklist de Verificação da Entrega

### 📌 Semana 01
- [x] A instalação das dependências funciona seguindo o README.
- [x] A aplicação inicia sem erros.
- [x] Uma requisição `GET /` retorna status 200.
- [x] A resposta possui o cabeçalho `Content-Type` indicando `application/json`.
- [x] O corpo contém o objeto JSON solicitado.

### 📌 Semana 02
- [x] A rota `POST /chamados` cadastra em memória gerando ID automático e status `"aberto"`, retornando status `201`.
- [x] A rota `GET /chamados` lista todos os chamados cadastrados ou retorna `[]`.
- [x] A rota `GET /chamados/{id}` retorna o chamado correto (status 200) ou mensagem de erro com status `404`.
- [x] As respostas mantêm o cabeçalho `Content-Type: application/json`.

### 📌 Semana 03
- [x] Rota `PUT /chamados/{id}` atualiza os campos mantendo o ID e retorna status `200` (ou `404` se inexistente).
- [x] Rota `DELETE /chamados/{id}` remove o registro e retorna status `204` sem corpo (ou `404` se inexistente).
- [x] Todas as rotas documentadas com Flasgger em `/apidocs/` e `/apispec_1.json`.
- [x] Roteiro de testes manuais executado e registrado no arquivo `TESTES.md`.
