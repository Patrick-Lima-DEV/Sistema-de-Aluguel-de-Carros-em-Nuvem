# 🏗️ Arquitetura do Sistema

## Visão Geral

O sistema segue uma arquitetura em camadas com separação clara de responsabilidades:

```
┌─────────────────────────────────────────────────┐
│              FRONTEND (HTML + JS)               │
│         Interface do Usuário / UI/UX            │
└────────────────────┬────────────────────────────┘
                     │ HTTP REST
┌────────────────────▼────────────────────────────┐
│           FASTAPI APPLICATION SERVER            │
├─────────────────────────────────────────────────┤
│  ┌─ ROUTES LAYER ──────────────────────────┐   │
│  │ /clientes, /veiculos, /locacoes         │   │
│  └─ Validação de entrada (request)        ─┘   │
│                     ▼                           │
│  ┌─ SERVICES LAYER ─────────────────────────┐  │
│  │ BusinessLogic                           │  │
│  │ - ClienteService                        │  │
│  │ - VeiculoService                        │  │
│  │ - LocacaoService                        │  │
│  └────────────────────────────────────────┬┘  │
│                     ▼                          │
│  ┌─ MODELS LAYER ──────────────────────────┐  │
│  │ SQLAlchemy ORM                          │  │
│  │ - Cliente                               │  │
│  │ - Veiculo                               │  │
│  │ - Locacao                               │  │
│  └────────────────────────────────────────┬┘  │
│                     ▼                          │
│  ┌─ SCHEMAS LAYER ──────────────────────────┐ │
│  │ Pydantic Validation                     │ │
│  │ - ClienteCreate/Response                │ │
│  │ - VeiculoCreate/Response                │ │
│  │ - LocacaoCreate/Response                │ │
│  └────────────────────────────────────────┬┘ │
└────────────────────▼────────────────────────────┘
                     │ SQL
┌────────────────────▼────────────────────────────┐
│          DATABASE (SQLite / PostgreSQL)         │
│  ┌─ TABLES ──────────────────────────────┐    │
│  │ - clientes                            │    │
│  │ - veiculos                            │    │
│  │ - locacoes                            │    │
│  └───────────────────────────────────────┘    │
└─────────────────────────────────────────────────┘
```

---

## Camadas da Aplicação

### 1. **FRONTEND LAYER**
**Arquivos**: `frontend/index.html`, `frontend/app.js`

- Interface responsiva em HTML5 + CSS3
- JavaScript vanilla para interatividade
- Requisições HTTP via Fetch API
- Comunicação com backend via JSON

**Componentes**:
- Dashboard com estatísticas
- Formulários de cadastro
- Tabelas de listagem
- Modais para ações

---

### 2. **ROUTES LAYER**
**Arquivos**: `backend/app/routes/*.py`

Define os **endpoints HTTP** da API:

```python
@router.post("/clientes/")
def criar_cliente(cliente: ClienteCreate, db: Session = Depends(get_db)):
    return ClienteService.criar_cliente(db, cliente)
```

**Responsabilidades**:
- ✓ Mapear URLs para funções
- ✓ Validar parâmetros de entrada
- ✓ Documentacion automática (Swagger)
- ✓ Retornar respostas HTTP apropriadas

---

### 3. **SERVICES LAYER**
**Arquivos**: `backend/app/services/*.py`

Contém toda a **lógica de negócio**:

```python
class ClienteService:
    @staticmethod
    def criar_cliente(db: Session, cliente_data: ClienteCreate) -> Cliente:
        # Validar dados
        # Criar registro
        # Retornar resultado
```

**Responsabilidades**:
- ✓ Implementar regras de negócio
- ✓ Validações de lógica (não apenas de tipo)
- ✓ Tratamento de erros
- ✓ Transações de banco de dados
- ✓ Manter separado de HTTP concerns

---

### 4. **MODELS LAYER**
**Arquivos**: `backend/app/models/*.py`

Define estrutura do **banco de dados** com SQLAlchemy ORM:

```python
class Cliente(Base):
    __tablename__ = "clientes"
    
    id = Column(Integer, primary_key=True)
    nome = Column(String(255), nullable=False)
    email = Column(String(255), unique=True)
    # ...
    locacoes = relationship("Locacao", back_populates="cliente")
```

**Responsabilidades**:
- ✓ Definir estrutura das entidades
- ✓ Relacionamentos entre tabelas
- ✓ Constraints e validações de BD
- ✓ Índices para performance

---

### 5. **SCHEMAS LAYER**
**Arquivos**: `backend/app/schemas/*.py`

Define **validação de dados** com Pydantic:

```python
class ClienteCreate(BaseModel):
    nome: str = Field(..., min_length=3, max_length=255)
    email: EmailStr
    telefone: str = Field(..., regex=r"^\d{10,20}$")
    cpf: str = Field(..., regex=r"^\d{3}\.\d{3}\.\d{3}-\d{2}$")
```

**Responsabilidades**:
- ✓ Validar tipos de dados
- ✓ Validações customizadas (regex, ranges)
- ✓ Transformações de dados
- ✓ Documentação automática de tipos

---

### 6. **DATABASE LAYER**
**Arquivos**: `backend/app/models/database.py`

Gerencia **conexão com banco de dados**:

```python
DATABASE_URL = "sqlite:///./car_rental.db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

**Responsabilidades**:
- ✓ Configuração de conexão
- ✓ Gerenciamento de sessões
- ✓ Dependency injection (FastAPI)

---

## Fluxo de uma Requisição

### Exemplo: Criar um Cliente

```
1. FRONTEND
   └─ Usuário preenche formulário
   └─ JavaScript faz POST para /api/v1/clientes/
   └─ Envia JSON

2. ROUTES (ClienteRoutes)
   └─ Recebe requisição em criar_cliente()
   └─ FastAPI injeta dependencies (db)
   └─ Chama ClienteService.criar_cliente()

3. SCHEMAS (ClienteCreate)
   └─ Pydantic valida JSON recebido
   └─ Se inválido: 422 Unprocessable Entity
   └─ Se válido: passa para service

4. SERVICES (ClienteService)
   └─ Recebe dados validados
   └─ Executa lógica de negócio
   └─ Valida regras (email único, CPF válido)
   └─ Cria instância de Cliente (Model)
   └─ Persiste no banco via db.add() e db.commit()

5. MODELS (Cliente)
   └─ SQLAlchemy mapeia para SQL
   └─ INSERT no banco de dados

6. RESPONSE (ClienteResponse Schema)
   └─ Serializa resposta com Pydantic
   └─ Retorna JSON para frontend
   └─ Status 201 Created

7. FRONTEND
   └─ Recebe resposta
   └─ Valida status/dados
   └─ Atualiza UI (lista de clientes)
   └─ Mostra mensagem de sucesso
```

---

## Padrões de Design Implementados

### 1. **Dependency Injection**
```python
def criar_cliente(cliente: ClienteCreate, db: Session = Depends(get_db)):
    # FastAPI injeta 'db' automaticamente
```

### 2. **Service Pattern**
```python
# Routes delegam lógica para Services
return ClienteService.criar_cliente(db, cliente)
```

### 3. **Request/Response Models**
```python
# Input validation
class ClienteCreate(BaseModel): ...

# Output serialization
class ClienteResponse(BaseModel): ...
```

### 4. **Separation of Concerns**
- Routes: HTTP concerns
- Services: Business logic
- Models: Data persistence
- Schemas: Data validation

### 5. **Repository Pattern** (via SQLAlchemy)
```python
cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
```

---

## Integração com Azure

### App Service
- FastAPI roda como aplicação web gerenciada
- Auto-scaling baseado em demanda
- CI/CD automático

### Database
- PostgreSQL em vez de SQLite
- Apenas mudar CONNECTION_STRING
- Backups automáticos

### Storage
- Logs armazenados no Azure Storage
- Arquivos de upload em blob storage

### API Management
- Rate limiting
- Autenticação centralizada
- Analytics e monitoring

---

## Escalabilidade

O design atual permite:

1. **Escalar horizontalmente**
   - Múltiplas instâncias do app
   - Load balancer distribui requisições
   - Banco de dados gerenciado

2. **Escalar verticalmente**
   - Machine com mais CPU/RAM
   - Cache layer (Redis)
   - CDN para frontend

3. **Adicionar novos recursos**
   - Apenas adicionar novos routers
   - Novo service para lógica
   - Novo model para persistência

---

## Segurança por Camada

| Camada | Mecanismo |
|--------|-----------|
| **Frontend** | HTTPS only, CSP headers |
| **Routes** | Validação de entrada, CORS |
| **Services** | Autorização, rate limiting |
| **Database** | Prepared statements, foreign keys |
| **Server** | Env vars, secrets management |

---

## Performance Considerations

1. **Caching**
   - Redis para sessões
   - ETags para respostas
   - Cache headers apropriados

2. **Database**
   - Índices em colunas frequentes
   - Connection pooling
   - Queries otimizadas

3. **Async**
   - FastAPI é nativo async
   - Operações I/O não bloqueiam
   - Background tasks para emails

4. **CDN**
   - Frontend estático via CDN
   - Reduz latência global
   - Economiza banda de servidor

---

## Monitoramento

```python
# Logging em cada camada
logger.info(f"Cliente criado: {cliente.id}")
logger.error(f"Erro ao criar cliente: {str(e)}")
```

Com Azure Monitor:
- Logs centralizados
- Alertas automáticos
- Dashboards
- Application Insights

---

**Esta arquitetura foi projetada para ser:**
- ✅ Escalável
- ✅ Mantível
- ✅ Testável
- ✅ Segura
- ✅ Performática
- ✅ Profissional
