# 🧪 Exemplos de Requisições da API

## Base URL
```
http://localhost:8000/api/v1
```

## Documentação Interativa
```
http://localhost:8000/docs
```

---

## 👥 CLIENTES

### 1. Criar um Cliente
```bash
curl -X POST "http://localhost:8000/api/v1/clientes/" \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "João Silva",
    "email": "joao@email.com",
    "telefone": "(11) 98765-4321",
    "cpf": "123.456.789-10",
    "endereco": "Rua das Flores 123, São Paulo - SP"
  }'
```

**Resposta (201):**
```json
{
  "id": 1,
  "nome": "João Silva",
  "email": "joao@email.com",
  "telefone": "(11) 98765-4321",
  "cpf": "123.456.789-10",
  "endereco": "Rua das Flores 123, São Paulo - SP",
  "ativo": true,
  "criado_em": "2024-03-24T10:30:00",
  "atualizado_em": "2024-03-24T10:30:00"
}
```

### 2. Listar Clientes
```bash
curl -X GET "http://localhost:8000/api/v1/clientes/" \
  -H "accept: application/json"
```

**Resposta (200):**
```json
[
  {
    "id": 1,
    "nome": "João Silva",
    "email": "joao@email.com",
    "telefone": "(11) 98765-4321",
    "ativo": true
  },
  {
    "id": 2,
    "nome": "Maria Santos",
    "email": "maria@email.com",
    "telefone": "(11) 97777-8888",
    "ativo": true
  }
]
```

### 3. Obter Cliente Específico
```bash
curl -X GET "http://localhost:8000/api/v1/clientes/1" \
  -H "accept: application/json"
```

### 4. Atualizar Cliente
```bash
curl -X PUT "http://localhost:8000/api/v1/clientes/1" \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "João Paulo Silva",
    "telefone": "(11) 99999-9999"
  }'
```

### 5. Deletar Cliente (Soft Delete)
```bash
curl -X DELETE "http://localhost:8000/api/v1/clientes/1" \
  -H "accept: application/json"
```

---

## 🚙 VEÍCULOS

### 1. Criar um Veículo
```bash
curl -X POST "http://localhost:8000/api/v1/veiculos/" \
  -H "Content-Type: application/json" \
  -d '{
    "marca": "Toyota",
    "modelo": "Corolla",
    "ano": 2023,
    "placa": "ABC-1234",
    "cor": "Branco",
    "tipo": "Carro",
    "diaria_preco": 150.00,
    "combustivel": "Gasolina"
  }'
```

**Resposta (201):**
```json
{
  "id": 1,
  "marca": "Toyota",
  "modelo": "Corolla",
  "ano": 2023,
  "placa": "ABC-1234",
  "cor": "Branco",
  "tipo": "Carro",
  "diaria_preco": 150.0,
  "status": "disponivel",
  "quilometragem": 0,
  "combustivel": "Gasolina",
  "ativo": true,
  "criado_em": "2024-03-24T10:35:00",
  "atualizado_em": "2024-03-24T10:35:00"
}
```

### 2. Listar Veículos
```bash
curl -X GET "http://localhost:8000/api/v1/veiculos/" \
  -H "accept: application/json"
```

### 3. Listar Veículos Disponíveis
```bash
curl -X GET "http://localhost:8000/api/v1/veiculos/disponiveis/" \
  -H "accept: application/json"
```

**Resposta (200):**
```json
[
  {
    "id": 1,
    "marca": "Toyota",
    "modelo": "Corolla",
    "ano": 2023,
    "placa": "ABC-1234",
    "cor": "Branco",
    "tipo": "Carro",
    "diaria_preco": 150.0,
    "quilometragem": 0
  }
]
```

### 4. Atualizar Veículo
```bash
curl -X PUT "http://localhost:8000/api/v1/veiculos/1" \
  -H "Content-Type: application/json" \
  -d '{
    "diaria_preco": 180.00
  }'
```

### 5. Deletar Veículo
```bash
curl -X DELETE "http://localhost:8000/api/v1/veiculos/1" \
  -H "accept: application/json"
```

---

## 📋 LOCAÇÕES

### 1. Criar uma Locação
```bash
curl -X POST "http://localhost:8000/api/v1/locacoes/" \
  -H "Content-Type: application/json" \
  -d '{
    "cliente_id": 1,
    "veiculo_id": 1,
    "data_inicio": "2024-03-25T10:00:00",
    "data_fim_prevista": "2024-03-27T10:00:00",
    "quilometragem_inicio": 15000
  }'
```

**Resposta (201):**
```json
{
  "id": 1,
  "cliente_id": 1,
  "veiculo_id": 1,
  "data_inicio": "2024-03-25T10:00:00",
  "data_fim_prevista": "2024-03-27T10:00:00",
  "data_fim_real": null,
  "diarias": 3,
  "valor_diaria": 150.0,
  "valor_total": 450.0,
  "quilometragem_inicio": 15000,
  "quilometragem_fim": null,
  "status": "ativa",
  "observacoes": null,
  "criado_em": "2024-03-24T10:45:00",
  "atualizado_em": "2024-03-24T10:45:00"
}
```

### 2. Listar Locações
```bash
curl -X GET "http://localhost:8000/api/v1/locacoes/" \
  -H "accept: application/json"
```

### 3. Listar Locações Ativas
```bash
curl -X GET "http://localhost:8000/api/v1/locacoes/ativas/" \
  -H "accept: application/json"
```

### 4. Listar Histórico de Cliente
```bash
curl -X GET "http://localhost:8000/api/v1/locacoes/cliente/1" \
  -H "accept: application/json"
```

### 5. Finalizar Locação
```bash
curl -X POST "http://localhost:8000/api/v1/locacoes/1/finalizar" \
  -H "Content-Type: application/json" \
  -d '{
    "quilometragem_fim": 15350,
    "observacoes": "Veículo em perfeito estado"
  }'
```

**Resposta (200):**
```json
{
  "id": 1,
  "cliente_id": 1,
  "veiculo_id": 1,
  "data_inicio": "2024-03-25T10:00:00",
  "data_fim_prevista": "2024-03-27T10:00:00",
  "data_fim_real": "2024-03-27T10:15:00",
  "diarias": 3,
  "valor_diaria": 150.0,
  "valor_total": 450.0,
  "quilometragem_inicio": 15000,
  "quilometragem_fim": 15350,
  "status": "concluida",
  "observacoes": "Veículo em perfeito estado",
  "criado_em": "2024-03-24T10:45:00",
  "atualizado_em": "2024-03-27T10:15:00"
}
```

### 6. Cancelar Locação
```bash
curl -X POST "http://localhost:8000/api/v1/locacoes/1/cancelar" \
  -H "accept: application/json"
```

---

## 📊 ENDPOINTS GERAIS

### Health Check
```bash
curl -X GET "http://localhost:8000/health" \
  -H "accept: application/json"
```

### Root Endpoint
```bash
curl -X GET "http://localhost:8000/" \
  -H "accept: application/json"
```

---

## 📝 Notas Importantes

- Todas as datas devem estar em formato ISO 8601 (YYYY-MM-DDTHH:MM:SS)
- CPF deve estar no formato: XXX.XXX.XXX-XX
- Placa deve estar no formato: ABC-1234 ou XXXXXX
- Preços devem ser números decimais (ex: 150.00)
- Códigos de status HTTP:
  - 200: OK
  - 201: Criado com sucesso
  - 400: Erro na requisição
  - 404: Não encontrado
  - 500: Erro interno do servidor

---

## 🔌 Importar no Postman

Para facilitar os testes, você pode importar a coleção abaixo no Postman clicando em "Import" > "Raw text" e colando o JSON.
