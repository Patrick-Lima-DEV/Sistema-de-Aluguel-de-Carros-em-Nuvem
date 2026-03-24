# Scripts úteis para o projeto

## Development

### Rodar aplicação em desenvolvimento
```bash
cd backend
python -m uvicorn app.main:app --reload
```

### Instalar dependências
```bash
cd backend
pip install -r requirements.txt
```

### Criar banco de dados
```bash
cd backend
python -c "from app.models.database import Base, engine; Base.metadata.create_all(bind=engine); print('Database created!')"
```

---

## Docker

### Build da imagem
```bash
docker build -t car-rental-api .
```

### Rodar container
```bash
docker run -p 8000:8000 car-rental-api
```

### Docker Compose - Start
```bash
docker-compose up -d
```

### Docker Compose - Stop
```bash
docker-compose down
```

### Docker Compose - Logs
```bash
docker-compose logs -f backend
```

---

## Tests

### Rodar testes (quando implementados)
```bash
cd backend
pytest
```

### Com coverage
```bash
cd backend
pytest --cov=app
```

---

## Deployment

### Azure Login
```bash
az login
```

### Create Resource Group
```bash
az group create --name car-rental-rg --location brazilsouth
```

### Deploy to Azure
```bash
az webapp up --resource-group car-rental-rg \
  --name car-rental-api \
  --runtime "PYTHON|3.11" \
  --sku B1
```

---

## Database

### Conectar ao SQLite
```bash
sqlite3 car_rental.db
```

### Ver tabelas
```sql
.tables
```

### Fazer backup
```bash
cp car_rental.db car_rental.backup.db
```

---

## API Testing

### Health Check
```bash
curl http://localhost:8000/health
```

### Acessar Documentação
```
http://localhost:8000/docs
```

### Acessar ReDoc
```
http://localhost:8000/redoc
```

---

## Git Workflow

### Iniciar novo repositório
```bash
git init
git add .
git commit -m "Initial commit: Car Rental System"
git branch -M main
git remote add origin <seu-repositorio-github>
git push -u origin main
```

### Atualizar repositório
```bash
git add .
git commit -m "Sua mensagem"
git push
```

---

## Troubleshooting

### Erro: Port 8000 already in use
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -i :8000
kill -9 <PID>
```

### Erro: Module not found
```bash
pip install -r requirements.txt
```

### Erro: Database locked
```bash
rm car_rental.db
# E deixe a aplicação recriar o banco
```

---

## Performance

### Ver requisições lentas
```bash
# Obs: Implementar logging de performance
tail -f app.log | grep "Duration:"
```

### Monitorar uso de memória
```bash
docker stats car-rental-api
```

---

## Manutenção

### Limpeza de arquivos
```bash
# Remover __pycache__
find . -type d -name __pycache__ -exec rm -rf {} +

# Remover .pyc
find . -type f -name "*.pyc" -delete

# Limpar Docker
docker system prune -a
```

---

## CI/CD

### GitHub Actions (exemplo)
```yaml
name: Deploy

on:
  push:
    branches: [ main ]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: 3.11
      - run: pip install -r backend/requirements.txt
      - run: cd backend && pytest
```

---

## Documentação

### Gerar requisições do Postman
1. Ir para http://localhost:8000/docs
2. Clicar em "Download" 
3. Importar no Postman

### Atualizar documentação
Editar docstrings nas funções e rotas para atualizar Swagger automaticamente.

---

## Contatos e Links

- FastAPI: https://fastapi.tiangolo.com
- SQLAlchemy: https://sqlalchemy.org
- Azure: https://azure.microsoft.com
- Docker: https://www.docker.com
