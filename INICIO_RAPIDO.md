# 🚀 GUIA RÁPIDO - Como Começar

## ✅ Checklist de Inicio

Seu projeto está **100% pronto**! Siga este checklist para começar:

### Passo 1: Preparar Ambiente
- [ ] Ter Python 3.11+ instalado
- [ ] Ter Git instalado
- [ ] Docker instalado (opcional, mas recomendado)

### Passo 2: Executar Projeto

#### Opção A: Python Local (Mais Rápido - 2 minutos)
```bash
# 1. Navegar para pasta backend
cd backend

# 2. Criar ambiente virtual
python -m venv venv

# 3. Ativar (Windows)
venv\Scripts\activate

# 3. Ativar (Linux/Mac)
source venv/bin/activate

# 4. Instalar dependências
pip install -r requirements.txt

# 5. Rodar servidor
python -m uvicorn app.main:app --reload

# 6. Abrir no navegador
# Backend: http://localhost:8000
# Documentação: http://localhost:8000/docs
# Frontend: Abrir frontend/index.html
```

#### Opção B: Docker (Mais Profissional - 5 minutos)
```bash
# 1. Navegar para raiz do projeto
cd ..

# 2. Executar Docker Compose
docker-compose up -d

# 3. Acessar
# Backend: http://localhost:8000
# Frontend: http://localhost
# Documentação: http://localhost:8000/docs
```

### Passo 3: Testar API

#### Via Swagger UI (Mais Fácil)
```
Ir para: http://localhost:8000/docs
```

#### Via cURL (Terminal)
```bash
# Criar um cliente
curl -X POST "http://localhost:8000/api/v1/clientes/" \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Seu Nome",
    "email": "seu@email.com",
    "telefone": "(11) 98765-4321",
    "cpf": "123.456.789-10",
    "endereco": "Sua Rua 123"
  }'
```

### Passo 4: Explorar Frontend
```
1. Abrir browser
2. Navegar para: http://localhost/
   (ou abrir frontend/index.html diretamente)
3. Testes recursos:
   - 📊 Dashboard
   - 👥 Cadastrar cliente
   - 🚙 Cadastrar veículo
   - 📋 Criar locação
```

### Passo 5: Usar Dados de Teste (Opcional)
```bash
cd backend
python seed_data.py
```

Isso criará:
- ✅ 4 clientes de exemplo
- ✅ 6 veículos de exemplo
- ✅ 3 locações de exemplo

---

## 📚 Leitura Recomendada

### Para Entender o Projeto
1. **[README.md](README.md)** - Visão geral
2. **[RESUMO.md](RESUMO.md)** - O que foi desenvolvido
3. **[docs/ARQUITECTURA.md](docs/ARQUITECTURA.md)** - Como funciona

### Para Usar a API
1. **[backend/README.md](backend/README.md)** - Documentação backend
2. **[docs/requisicoes.md](docs/requisicoes.md)** - Exemplos de requisições
3. **[http://localhost:8000/docs](http://localhost:8000/docs)** - Swagger interativo

### Para Fazer Deploy
1. **[docs/AZURE_DEPLOY.md](docs/AZURE_DEPLOY.md)** - Guia Azure completo
2. **[SCRIPTS.md](SCRIPTS.md)** - Comandos úteis

---

## 🔥 Comandos Mais Utilizados

### Backend

```bash
# Instalar dependências
pip install -r requirements.txt

# Rodar servidor
python -m uvicorn app.main:app --reload

# Gerar dados de teste
python seed_data.py

# Rodar testes (quando implementados)
pytest

# Ver logs da aplicação
tail -f app.log
```

### Docker

```bash
# Iniciar containers
docker-compose up -d

# Parar containers
docker-compose down

# Ver logs
docker-compose logs -f backend

# Rebuild (se fizer alterações)
docker-compose up -d --build
```

### Git

```bash
# Inicializar repo local
git init
git add .
git commit -m "Initial commit: Car Rental System"

# Conectar com GitHub
git remote add origin <seu-repositorio>
git branch -M main
git push -u origin main
```

### Azure

```bash
# Login
az login

# Criar resource group
az group create --name car-rental-rg --location brazilsouth

# Deploy
az webapp up --resource-group car-rental-rg \
  --name car-rental-api \
  --runtime "PYTHON|3.11" \
  --sku B1
```

---

## 🐛 Troubleshooting

### Erro: Command not found: python
```bash
# Use python3 em Linux/Mac
python3 -m venv venv
python3 -m pip install -r requirements.txt
python3 -m uvicorn app.main:app --reload
```

### Erro: Port 8000 already in use
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -i :8000
kill -9 <PID>
```

### Erro: ModuleNotFoundError
```bash
# Certifique-se que venv está ativado
# Windows: venv\Scripts\activate
# Linux/Mac: source venv/bin/activate

# Reinstale dependências
pip install -r requirements.txt --upgrade
```

### Erro: Database locked
```bash
# Remova o banco e deixe recriado
rm *.db
# Reinicie o servidor
```

### CORS Error no Frontend
```bash
# Verifique se CORS_ORIGINS está correto no .env
CORS_ORIGINS=["*"]
# Ou especifique seu domínio:
CORS_ORIGINS=["http://localhost", "http://localhost:3000"]
```

---

## 📋 Estrutura de Pastas Explicada

```
car-rental-system/          ← Raiz do projeto

├── backend/                ← API Python
│   ├── app/
│   │   ├── main.py         ← Arquivo principal (execute isto)
│   │   ├── models/         ← Banco de dados
│   │   ├── routes/         ← Endpoints HTTP
│   │   ├── services/       ← Lógica de negócio
│   │   └── schemas/        ← Validação de dados
│   ├── requirements.txt    ← Dependências (pip install -r)
│   ├── seed_data.py        ← Gera dados de teste
│   └── .env                ← Configurações

├── frontend/               ← Interface do usuário
│   ├── index.html          ← Abra No navegador (ou serve)
│   ├── app.js              ← Lógica JavaScript
│   └── index.css           ← Estilos (em index.html)

├── docs/                   ← Documentação
│   ├── ARQUITECTURA.md     ← Como funciona internamente
│   ├── AZURE_DEPLOY.md     ← Deploy em nuvem
│   └── requisicoes.md      ← Exemplos de API

├── Dockerfile              ← Docker configuration
├── docker-compose.yml      ← Docker Compose (execute isto)
├── nginx.conf              ← Configuração Nginx

├── README.md               ← Documentação principal
├── RESUMO.md               ← Resumo do que foi entregue
├── SCRIPTS.md              ← Scripts úteis
└── CONTRIBUTING.md         ← Como contribuir
```

---

## 🎯 Fluxo de Trabalho Recomendado

### Dia 1: Exploração

- [ ] Ler [README.md](README.md)
- [ ] Executar projeto localmente
- [ ] Testar endpoints no Swagger
- [ ] Verificar frontend funcional

### Dia 2: Entender o Código

- [ ] Ler [docs/ARQUITECTURA.md](docs/ARQUITECTURA.md)
- [ ] Explorar estrutura Python
- [ ] Entender fluxo requisição-resposta
- [ ] Ver relações no banco de dados

### Dia 3: Modificação

- [ ] Adicionar novo campo em Cliente
- [ ] Criar novo endpoint
- [ ] Adicionar validação customizada
- [ ] Testar mudanças

### Dia 4: Deploy

- [ ] Configurar Azure
- [ ] Fazer primeiro deploy
- [ ] Testar em produção
- [ ] Realizar ajustes

### Dia 5: Portfólio

- [ ] Criar repositório GitHub
- [ ] Push do projeto
- [ ] Adicionar ao portfólio
- [ ] Documentar aprendizados

---

## 🚀 Antes de Usar em Entrevista

### ✅ Checklist Final

- [ ] Projeto roda sem erros localmente
- [ ] Documentação está clara
- [ ] Código é profissional e bem comentado
- [ ] README é atraente
- [ ] GitHub está limpo (.gitignore aplicado)
- [ ] Exemplos funcionam (requisições cURL)
- [ ] Frontend é responsivo
- [ ] Tem dados de teste
- [ ] Sabe explicar a arquitetura
- [ ] Pode responder perguntas técnicas

### 📸 Screenshots para Portfólio

Capture:
- Dashboard da aplicação
- Swagger documentation
- Requisições funcionando
- Frontend responsivo
- Estrutura do projeto

---

## 💡 Personalizações Sugeridas

### Para Impressionar Mais:

1. **Adicione Autenticação JWT**
   - Proteja os endpoints
   - Mostrar conhecimento de segurança

2. **Crie Testes Unitários**
   - Pytest para backend
   - Jest para frontend

3. **Adicione Relatórios**
   - PDF de locações
   - Gráficos de receita
   - Exportar dados CSV

4. **Implemente Notificações**
   - Email ao confirmar locação
   - SMS de lembrete
   - Push notifications

5. **Aumente o Frontend**
   - Use React para deixar mais profissional
   - Adicione charts/gráficos
   - Melhor responsive design

---

## 📞 Contatos e Recursos

### Documentação Oficial
- **FastAPI**: https://fastapi.tiangolo.com
- **SQLAlchemy**: https://docs.sqlalchemy.org
- **Pydantic**: https://docs.pydantic.dev
- **Azure**: https://docs.microsoft.com/azure/

### Comunidades
- Stack Overflow: Tag `fastapi`
- GitHub Discussions: FastAPI repo
- Discord: Python Brasil, FastAPI

### Cursos (Para aprofundar)
- FastAPI official course (Juan García)
- Full Stack Python Development
- Azure Developer Associate

---

## 🎓 Aprendizados-Chave

Através deste projeto você aprendeu:

✅ **Backend profissional** com FastAPI
✅ **Validação de dados** com Pydantic
✅ **Banco de dados** com SQLAlchemy
✅ **REST API design** coreto
✅ **Frontend vanilla** sem frameworks
✅ **Docker** e containerização
✅ **Azure cloud** concepts
✅ **Documentação** clara e completa
✅ **Boas práticas** de código
✅ **Deployment** em produção

---

## ✨ Próximos Passos

### Imediato
1. Rodar o projeto
2. Testar endpoints
3. Explorar código

### Curto Prazo (1-2 semanas)
1. Adicionar autenticação
2. Criar testes
3. Melhorar frontend

### Médio Prazo (1-2 meses)
1. Deploy no Azure
2. Adicionar features
3. Otimizar performance

### Longo Prazo (3+ meses)
1. Mobile app
2. Analytics avançado
3. Machine Learning

---

## 🎉 Conclusão

Você agora tem um **projeto profissional e pronto para portfólio**!

Use-o para:
- ✅ Aprender desenvolvimento full-stack
- ✅ Mostrar em entrevistas
- ✅ Base para seus projetos
- ✅ Referência de boas práticas

**Feliz codificação! 🚀**

---

```
Se tiver dúvidas, consulte:
- README.md
- docs/
- Documentação FastAPI
- Seus próprios testes e experimentações
```
