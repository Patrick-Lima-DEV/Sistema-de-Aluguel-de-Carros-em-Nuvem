from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.models.database import get_db
from app.schemas import ClienteCreate, ClienteResponse, ClienteUpdate, ClienteListResponse
from app.services import ClienteService
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/clientes", tags=["Clientes"])

@router.post("/", response_model=ClienteResponse, status_code=201)
def criar_cliente(cliente: ClienteCreate, db: Session = Depends(get_db)):
    """
    Cria um novo cliente
    
    - **nome**: Nome completo (mín. 3 caracteres)
    - **email**: Email válido e único
    - **telefone**: Telefone (10-20 caracteres)
    - **cpf**: CPF no formato XXX.XXX.XXX-XX
    - **endereco**: Endereço completo (mín. 5 caracteres)
    """
    return ClienteService.criar_cliente(db, cliente)

@router.get("/{cliente_id}", response_model=ClienteResponse)
def obter_cliente(cliente_id: int, db: Session = Depends(get_db)):
    """Obtém detalhes de um cliente específico"""
    return ClienteService.obter_cliente(db, cliente_id)

@router.get("/", response_model=list[ClienteListResponse])
def listar_clientes(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    """Lista todos os clientes ativos com paginação"""
    return ClienteService.listar_clientes(db, skip, limit)

@router.put("/{cliente_id}", response_model=ClienteResponse)
def atualizar_cliente(
    cliente_id: int,
    cliente: ClienteUpdate,
    db: Session = Depends(get_db)
):
    """Atualiza dados de um cliente (apenas campos fornecidos)"""
    return ClienteService.atualizar_cliente(db, cliente_id, cliente)

@router.delete("/{cliente_id}")
def deletar_cliente(cliente_id: int, db: Session = Depends(get_db)):
    """Desativa um cliente (soft delete)"""
    return ClienteService.deletar_cliente(db, cliente_id)
