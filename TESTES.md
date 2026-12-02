# Registro de Testes Manuais - Semana 03

## Passo 1: Listar sem registros

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** Status `200` e array vazio `[]`.
- **Status observado:** `200`
- **Resultado observado:** `[]`
- **Indicação de sucesso ou falha:** Sucesso ✅

---

## Passo 2: Cadastrar dois chamados diferentes

- **Operação executada:** `POST /chamados` (x2)
- **JSON enviado (Chamado 1):**
  ```json
  {
    "titulo": "Erro no Login",
    "descricao": "Usuário não consegue acessar o sistema.",
    "solicitante": "Carlos",
    "prioridade": "alta"
  }
  ```
- **JSON enviado (Chamado 2):**
  ```json
  {
    "titulo": "Impressora sem papel",
    "descricao": "A impressora do financeiro precisa de recarga.",
    "solicitante": "Mariana",
    "prioridade": "baixa"
  }
  ```
- **Resultado esperado:** Status `201` em ambos, com IDs distintos e status inicial `"aberto"`.
- **Status observado:** `201`
- **Resultado observado:** Retornou os objetos criados com IDs `1` e `2` respectivamente, contendo o campo `"status": "aberto"`.
- **Indicação de sucesso ou falha:** Sucesso ✅

---

## Passo 3: Listar os chamados

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** Os dois registros cadastrados.
- **Status observado:** `200`
- **Resultado observado:** Array JSON contendo os chamados de ID 1 e ID 2.
- **Indicação de sucesso ou falha:** Sucesso ✅

---

## Passo 4: Consultar cada chamado pelo ID

- **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
- **Resultado esperado:** Status `200` e os dados correspondentes de cada ID.
- **Status observado:** `200`
- **Resultado observado:** Retornou detalhadamente o chamado 1 e o chamado 2.
- **Indicação de sucesso ou falha:** Sucesso ✅

---

## Passo 5: Atualizar o primeiro chamado

- **Operação executada:** `PUT /chamados/1`
- **JSON enviado:**
  ```json
  {
    "titulo": "Erro no Login - Em análise",
    "descricao": "Redefinição de senha solicitada.",
    "solicitante": "Carlos",
    "status": "em andamento",
    "prioridade": "alta"
  }
  ```
- **Resultado esperado:** Status `200`, mesmo ID (`1`) e campos atualizados.
- **Status observado:** `200`
- **Resultado observado:** Retornou a mensagem de edição com o objeto atualizado mantendo o ID `1`.
- **Indicação de sucesso ou falha:** Sucesso ✅

---

## Passo 6: Consultar os dois chamados novamente

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** Primeiro atualizado e segundo preservado.
- **Status observado:** `200`
- **Resultado observado:** Chamado 1 com os novos dados de status/descrição e Chamado 2 intacto.
- **Indicação de sucesso ou falha:** Sucesso ✅

---

## Passo 7: Excluir o primeiro chamado

- **Operação executada:** `DELETE /chamados/1`
- **Resultado esperado:** Status `204`, sem corpo.
- **Status observado:** `204`
- **Resultado observado:** Resposta vazia enviada com sucesso.
- **Indicação de sucesso ou falha:** Sucesso ✅

---

## Passo 8: Consultar o chamado excluído

- **Operação executada:** `GET /chamados/1`
- **Resultado esperado:** Status `404` e mensagem JSON informando que não foi encontrado.
- **Status observado:** `404`
- **Resultado observado:** `{"message": "Chamado não encontrado"}`
- **Indicação de sucesso ou falha:** Sucesso ✅

---

## Passo 9: Listar novamente

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** Apenas o segundo chamado.
- **Status observado:** `200`
- **Resultado observado:** Array contendo exclusivamente o chamado de ID 2.
- **Indicação de sucesso ou falha:** Sucesso ✅

---

## Passo 10: Atualizar e excluir um ID inexistente

- **Operação executada:** `PUT /chamados/999` e `DELETE /chamados/999`
- **JSON enviado (para o PUT):**
  ```json
  {
    "titulo": "Inexistente",
    "descricao": "Teste",
    "solicitante": "Ninguém",
    "status": "aberto",
    "prioridade": "baixa"
  }
  ```
- **Resultado esperado:** Status `404` em ambas as operações, sem alterar os registros existentes.
- **Status observado:** `404` em ambas as requisições.
- **Resultado observado:** `{"message": "Chamado não encontrado"}` retornado nas duas tentativas, mantendo o ID 2 preservado.
- **Indicação de sucesso ou falha:** Sucesso ✅
