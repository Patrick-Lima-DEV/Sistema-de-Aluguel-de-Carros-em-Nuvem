# 🚗 Sistema de Aluguel de Carros em Nuvem

**Projeto Full-Stack Profissional para Portfólio - Especializado em Azure**

> Um sistema completo de gerenciamento de aluguel de carros com API REST em Python/FastAPI, Frontend intuitivo e preparado para deploy em Azure.

---

## 📌 Descrição do Projeto

Este é um **projeto educacional e profissional** que demonstra:

✅ Arquitetura Full-Stack completa
✅ API REST robusta com FastAPI
✅ Frontend responsivo em HTML/JavaScript
✅ Padrões de código profissional (Clean Code, SOLID)
✅ Integração com Azure para deploy em produção
✅ Logging, validação e tratamento de erros
✅ Documentação Swagger/OpenAPI
✅ Estrutura escalável e mantível

---

## 🚀 Tecnologias Utilizadas

### Backend
- **FastAPI** 0.104.1 - Framework web moderno e rápido
- **SQLAlchemy** 2.0.23 - ORM para banco de dados
- **Pydantic** 2.5.0 - Validação de dados
- **Uvicorn** 0.24.0 - Servidor ASGI
- **Python** 3.11+

### Frontend
- **HTML5** - Markup semântico
- **CSS3** - Estilos responsivos com Flexbox/Grid
- **JavaScript Vanilla** - Lógica de cliente
- **Fetch API** - Requisições HTTP

### Banco de Dados
- **SQLite** para desenvolvimento
- **PostgreSQL** para produção (Azure)

### Cloud & DevOps
- **Azure App Service** - Hosting da aplicação
- **Azure Database** - Banco de dados gerenciado
- **Azure Storage** - Armazenamento de arquivos
- **Docker** - Containerização
- **Docker Compose** - Orquestração local

---

## 📁 Estrutura do Projeto

```
car-rental-system/
├── backend/
│   ├── app/
│   │   ├── core/              # Configurações e middleware
│   │   │   ├── config.py      # Settings da aplicação
│   │   │   └── middleware.py  # Logging, CORS, etc
│   │   ├── models/            # Modelos de dados (SQLAlchemy)
│   │   │   ├── database.py    # Configuração database
│   │   │   ├── cliente.py
│   │   │   ├── veiculo.py
│   │   │   └── locacao.py
│   │   ├── routes/            # Endpoints da API
│   │   │   ├── cliente_routes.py
│   │   │   ├── veiculo_routes.py
│   │   │   └── locacao_routes.py
│   │   ├── schemas/           # Validação (Pydantic)
│   │   │   ├── cliente.py
│   │   │   ├── veiculo.py
│   │   │   └── locacao.py
│   │   ├── services/          # Lógica de negócio
│   │   │   ├── cliente_service.py
│   │   │   ├── veiculo_service.py
│   │   │   └── locacao_service.py
│   │   └── main.py            # Aplicação principal
│   ├── requirements.txt       # Dependências Python
│   ├── .env                   # Variáveis de ambiente
│   └── README.md              # Documentação backend
├── frontend/
│   ├── index.html             # Página principal
│   ├── app.js                 # Lógica da aplicação
│   └── README.md              # Documentação frontend
├── docs/
│   ├── requisicoes.md         # Exemplos de requisições
│   └── AZURE_DEPLOY.md        # Guia de deploy no Azure
├── Dockerfile                 # Containerização
├── docker-compose.yml         # Orquestração local
├── nginx.conf                 # Configuração reverse proxy
└── README.md                  # Este arquivo
```

---

## ⚙️ Como Rodar Localmente

### Opção 1: Com Python Direto

#### 1.1 Pré-requisitos
```bash
# Python 3.11+
python --version

# Git
git --version
```

#### 1.2 Clonar/Navegar para o projeto
```bash
cd backend
```

#### 1.3 Criar ambiente virtual
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

#### 1.4 Instalar dependências
```bash
pip install -r requirements.txt
```

#### 1.5 Executar servidor
```bash
python -m uvicorn app.main:app --reload

# Servidor estará disponível em: http://localhost:8000
# Documentação: http://localhost:8000/docs
```

#### 1.6 Abrir Frontend
```bash
# Navegar para a pasta frontend
cd ../frontend

# Abrir index.html no navegador
# (Pode usar Live Server do VS Code)
```

---

### Opção 2: Com Docker Compose

#### 2.1 Pré-requisitos
```bash
# Docker Desktop instalado
docker --version
docker-compose --version
```

#### 2.2 Clonar/Navegar para o projeto
```bash
cd car-rental-system
```

#### 2.3 Iniciar containers
```bash
docker-compose up -d

# Outputs:
# Backend: http://localhost:8000
# Frontend: http://localhost
# Documentação: http://localhost:8000/docs
```

#### 2.4 Parar containers
```bash
docker-compose down
```

---

## 🧪 Testando a API

### Via Swagger UI (Recomendado)
```
http://localhost:8000/docs
```

### Via cURL
```bash
# Criar cliente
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

Ver arquivo [docs/requisicoes.md](docs/requisicoes.md) para mais exemplos.

---

## ☁️ Deploy no Azure

### Preparação Rápida
```bash
# 1. Login
az login

# 2. Criar resource group
az group create --name car-rental-rg --location brazilsouth

# 3. Deploy
az webapp up --resource-group car-rental-rg \
  --name car-rental-api \
  --runtime "PYTHON|3.11" \
  --sku B1
```

### Documentação Completa
Ver [docs/AZURE_DEPLOY.md](docs/AZURE_DEPLOY.md)

---

## 📊 Funcionalidades Implementadas

### ✅ Gestão de Clientes
- [x] Cadastrar novo cliente
- [x] Listar clientes
- [x] Obter detalhes do cliente
- [x] Atualizar dados do cliente
- [x] Deletar cliente (soft delete)

### ✅ Gestão de Veículos
- [x] Cadastrar novo veículo
- [x] Listar veículos
- [x] Listar veículos disponíveis
- [x] Atualizar dados do veículo
- [x] Deletar veículo (soft delete)
- [x] Controle de status (disponível/alugado/manutenção)

### ✅ Gestão de Locações
- [x] Criar nova locação
- [x] Listar locações
- [x] Listar locações ativas
- [x] Histórico de alugueis por cliente
- [x] Finalizar locação com quilometragem final
- [x] Cancelar locação
- [x] Cálculo automático de diárias e valor total

### ✅ Frontend
- [x] Dashboard com estatísticas
- [x] Interface responsiva
- [x] Formulários com validação
- [x] Listagem de dados em tabelas
- [x] Alertas e notificações
- [x] Modal para finalizações

---

## 💡 Insights e Aprendizados

### Arquitetura
- **Separação de responsabilidades**: Models, Routes, Services, Schemas
- **Validação em múltiplas camadas**: Pydantic no input, lógica no service
- **Tratamento de erros robusto**: HTTP exceptions apropriadas
- **Logging estruturado**: Rastreabilidade de eventos

### Segurança
- Validação de entrada com Pydantic
- Soft delete para dados históricos
- Relações foreign keys no banco
- CORS configurável

### Escalabilidade
- Arquitetura preparada para escalar
- Suporte a múltiplos bancos de dados
- Containerização com Docker
- Middleware extensível

### Código Limpo
- Nomes descritivos
- Funções pequenas e focadas
- Documentação inline
- Padrão Service/DAO

---

## 🔮 Possíveis Melhorias

### Curto Prazo
- [ ] Autenticação JWT
- [ ] Testes unitários (Pytest)
- [ ] Paginação aprimorada
- [ ] Filtros avançados
- [ ] Relatórios em PDF
- [ ] Envio de email

### Médio Prazo
- [ ] Autenticação OAuth2 (Google/Microsoft)
- [ ] Motor de cálculo de multas/taxas
- [ ] Integração com payment gateway
- [ ] Dashboard de analytics
- [ ] WebSocket para atualizações em tempo real
- [ ] Integração com SMS (Twilio)

### Longo Prazo
- [ ] Mobile app (React Native/Flutter)
- [ ] Previsão usando ML
- [ ] Integração com IoT de veículos
- [ ] Sistema de recomendação
- [ ] Blockchain para histórico imutável
- [ ] Análise de fraude com ML

---

## 🎓 Diferenciais do Projeto

### Código Profissional
✅ Estrutura escalável
✅ Padrões SOLID aplicados
✅ Type hints completos
✅ Documentação clara
✅ Erro handling robusto

### Documentação
✅ README completo
✅ Exemplos de requisições
✅ Guia de deployment
✅ Docstrings nas funções
✅ Comentários estratégicos

### DevOps
✅ Docker e Docker Compose
✅ Variáveis de ambiente
✅ Logging estruturado
✅ Pipeline Azure CI/CD ready
✅ Configuração de CORS

### UX/UI
✅ Interface intuitiva
✅ Responsiva (mobile-friendly)
✅ Validação frontend
✅ Feedback de usuário
✅ Loading states

---

## 🧪 Exemplos de Fluxo Completo

### Cenário: Alugar um Carro

1. **Criar Cliente**
```bash
curl -X POST "http://localhost:8000/api/v1/clientes/" \
  -H "Content-Type: application/json" \
  -d '{ "nome": "João", "email": "joao@email.com", ... }'
# Response: { "id": 1, ... }
```

2. **Criar Veículo**
```bash
curl -X POST "http://localhost:8000/api/v1/veiculos/" \
  -H "Content-Type: application/json" \
  -d '{ "marca": "Toyota", "modelo": "Corolla", ... }'
# Response: { "id": 1, ... }
```

3. **Criar Locação**
```bash
curl -X POST "http://localhost:8000/api/v1/locacoes/" \
  -H "Content-Type: application/json" \
  -d '{ "cliente_id": 1, "veiculo_id": 1, ... }'
# Response: { "id": 1, "valor_total": 450.00, ... }
```

4. **Finalizar Locação**
```bash
curl -X POST "http://localhost:8000/api/v1/locacoes/1/finalizar" \
  -H "Content-Type: application/json" \
  -d '{ "quilometragem_fim": 15350, "observacoes": "OK" }'
# Response: { "id": 1, "status": "concluida", ... }
```

---

## 📚 Recursos Adicionais

- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org)
- [Pydantic Documentation](https://docs.pydantic.dev)
- [Azure Docs](https://docs.microsoft.com/azure)
- [Docker Documentation](https://docs.docker.com)

---

## 📄 Licença

Este projeto é fornecido como material educacional e pode ser livremente utilizado e modificado.

---

## 👥 Autor

Desenvolvido como projeto completo de portfólio para demonstrar habilidades em:
- Desenvolvimento Full-Stack
- Arquitetura de Software
- Cloud Computing (Azure)
- Boas Práticas de Código

---

## 📞 Suporte

Para dúvidas ou sugestões sobre o projeto:
1. Verifique a documentação em `/docs`
2. Consulte os exemplos de requisições
3. Execute o projeto localmente para testar

---

**⭐ Se este projeto foi útil, considere dar uma star! ⭐**

```
Última atualização: 24 de março de 2024
Versão: 1.0.0
Status: ✅ Production Ready
```
