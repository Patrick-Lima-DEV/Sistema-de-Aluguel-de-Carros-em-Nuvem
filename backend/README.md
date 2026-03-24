# Car Rental System - Backend API

Backend da aplicação desenvolvido em Python com FastAPI.

## Estrutura

```
backend/
├── app/
│   ├── core/           # Configurações e middleware
│   ├── models/         # Modelos SQLAlchemy
│   ├── routes/         # Rotas/endpoints da API
│   ├── schemas/        # Schemas Pydantic para validação
│   ├── services/       # Lógica de negócio
│   └── main.py         # Aplicação principal
├── requirements.txt    # Dependências Python
└── .env               # Variáveis de ambiente
```

## Principais Arquivos

- **models/**: Define as entidades do banco de dados (Cliente, Veículo, Locação)
- **schemas/**: Valida entrada/saída de dados usando Pydantic
- **services/**: Contém a lógica de negócio (criar, listar, atualizar, deletar)
- **routes/**: Define os endpoints da API
- **core/**: Configurações, middleware e setup da aplicação

## Como executar

```bash
# Instalar dependências
pip install -r requirements.txt

# Executar servidor
python -m uvicorn app.main:app --reload

# Acessar documentação
# http://localhost:8000/docs
```
