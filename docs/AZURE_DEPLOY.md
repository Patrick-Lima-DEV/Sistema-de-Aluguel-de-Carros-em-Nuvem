# ☁️ Guia de Deploy no Azure

## Tecnologias Azure Utilizadas

Este projeto foi preparado para ser deployado em múltiplos serviços Azure:

### 1. **Azure App Service**
Serviço gerenciado para rodar aplicações web escaláveis.

#### Pré-requisitos
- Conta Azure ativa
- Azure CLI instalado (`az` command)
- Python 3.9+ instalado localmente

#### Passos para Deploy

##### 1.1 Login no Azure
```bash
az login
```

##### 1.2 Criar Resource Group
```bash
az group create --name car-rental-rg --location brazilsouth
```

##### 1.3 Criar plano de App Service
```bash
az appservice plan create --name car-rental-plan \
  --resource-group car-rental-rg \
  --sku B1 \
  --is-linux
```

##### 1.4 Criar aplicação web
```bash
az webapp create --resource-group car-rental-rg \
  --plan car-rental-plan \
  --name car-rental-api \
  --runtime "PYTHON|3.11"
```

##### 1.5 Configurar deploy via Git
```bash
az webapp deployment source config-zip \
  -g car-rental-rg -n car-rental-api \
  --src <caminho-para-zip>
```

### 2. **Azure Database for PostgreSQL**
Banco de dados gerenciado (alternativa a SQLite).

#### Criar Servidor
```bash
az postgres server create \
  --resource-group car-rental-rg \
  --name car-rental-db \
  --location brazilsouth \
  --admin-user admin \
  --admin-password SecurePassword123!
```

#### Atualizar Connection String
```
postgresql://admin@car-rental-db:SecurePassword123!@car-rental-db.postgres.database.azure.com:5432/car_rental
```

### 3. **Azure Storage Account**
Para armazenar logs e arquivos.

```bash
az storage account create \
  --name carrentalstore \
  --resource-group car-rental-rg \
  --location brazilsouth \
  --sku Standard_LRS
```

### 4. **Azure API Management** (Conceitual)
Gerenciar, proteger e escalar a API.

```bash
az apim create \
  --name car-rental-apim \
  --resource-group car-rental-rg \
  --publisher-name "Car Rental" \
  --publisher-email admin@carrental.com \
  --sku-name Developer
```

---

## Estrutura para Deploy

### Arquivo: `backend/Dockerfile`
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV DATABASE_URL=sqlite:///./car_rental.db
ENV DEBUG=False

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Arquivo: `backend/azure-app-service.yaml`
```yaml
trigger:
  - main

pool:
  vmImage: 'ubuntu-latest'

variables:
  pythonVersion: '3.11'

stages:
- stage: Build
  jobs:
  - job: BuildJob
    steps:
    - task: UsePythonVersion@0
      inputs:
        versionSpec: '$(pythonVersion)'

    - script: |
        python -m pip install --upgrade pip
        pip install -r backend/requirements.txt
      displayName: 'Install dependencies'

    - script: |
        mkdir -p $(Build.ArtifactStagingDirectory)
        cp -r backend $(Build.ArtifactStagingDirectory)/
        cp -r frontend $(Build.ArtifactStagingDirectory)/
      displayName: 'Copy files'

    - task: PublishBuildArtifacts@1
      inputs:
        pathToPublish: '$(Build.ArtifactStagingDirectory)'

- stage: Deploy
  dependsOn: Build
  condition: succeeded()
  jobs:
  - deployment: DeployWeb
    environment: 'production'
    strategy:
      runOnce:
        deploy:
          steps:
          - task: AzureWebApp@1
            inputs:
              azureSubscription: 'Azure-Subscription'
              appType: 'webAppLinux'
              appName: 'car-rental-api'
              package: '$(Pipeline.Workspace)/drop'
```

---

## Variáveis de Ambiente no Azure

No Azure App Service, definir as seguintes variáveis:

```
APP_NAME=Car Rental System
APP_VERSION=1.0.0
DEBUG=False
DATABASE_URL=postgresql://user:pass@server.postgres.database.azure.com/car_rental
CORS_ORIGINS=["https://seu-dominio.com", "https://seu-frontend.azurewebsites.net"]
```

---

## Monitoramento e Logs

### Azure Monitor
```bash
az monitor metrics list \
  --resource car-rental-api \
  --resource-group car-rental-rg
```

### Logs Analytics
```bash
az monitor log-analytics workspace list \
  --resource-group car-rental-rg
```

---

## Custos Estimados

| Serviço | SKU | Custo Mensal |
|---------|-----|-------------|
| App Service | B1 | ~R$ 260 |
| PostgreSQL | B1 | ~R$ 400 |
| Storage | Standard LRS | ~R$ 50 |
| **Total** | | **~R$ 710/mês** |

---

## Dicas Importantes

1. **Segurança**: Usar Azure Key Vault para credenciais
2. **Scaling**: App Service pode escalar automaticamente
3. **CDN**: Use Azure CDN para frontend estático
4. **Backup**: Configure backups automáticos do banco
5. **Domínio**: Vincular domínio personalizado ao App Service

---

## Referências

- [Azure App Service Documentation](https://docs.microsoft.com/en-us/azure/app-service/)
- [Azure Database for PostgreSQL](https://docs.microsoft.com/en-us/azure/postgresql/)
- [Azure CLI Reference](https://docs.microsoft.com/en-us/cli/azure/)
