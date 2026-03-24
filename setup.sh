#!/bin/bash

# Script para inicializar ambiente de desenvolvimento

echo "🚗 Car Rental System - Setup Script"
echo "===================================="

# Cores
GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Verificar Python
echo -e "${BLUE}Verificando Python...${NC}"
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Python 3 não encontrado. Por favor, instale Python 3.11+${NC}"
    exit 1
fi
python3 --version

# Navegar para backend
cd backend

# Criar virtual environment
echo -e "${BLUE}Criando Virtual Environment...${NC}"
python3 -m venv venv

# Ativar virtual environment
echo -e "${BLUE}Ativando Virtual Environment...${NC}"
source venv/bin/activate 2>/dev/null || . venv/Scripts/activate 2>/dev/null

# Instalar dependências
echo -e "${BLUE}Instalando Dependências...${NC}"
pip install -q -r requirements.txt

# Criar banco de dados
echo -e "${BLUE}Inicializando Banco de Dados...${NC}"
python3 << EOF
from app.models.database import Base, engine
Base.metadata.create_all(bind=engine)
print("✓ Banco de dados criado")
EOF

echo -e "${GREEN}✓ Setup completo!${NC}"
echo -e "${GREEN}Para iniciar o servidor, execute:${NC}"
echo -e "${BLUE}cd backend${NC}"
echo -e "${BLUE}source venv/bin/activate${NC}"
echo -e "${BLUE}python -m uvicorn app.main:app --reload${NC}"
