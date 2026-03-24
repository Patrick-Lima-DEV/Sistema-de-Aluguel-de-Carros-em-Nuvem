from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.models.database import get_db
from app.schemas import LocacaoCreate, LocacaoResponse, LocacaoListResponse, LocacaoFinalize
from app.services import LocacaoService
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/locacoes", tags=["Locações"])

@router.post("/", response_model=LocacaoResponse, status_code=201)
def criar_locacao(locacao: LocacaoCreate, db: Session = Depends(get_db)):
    """
    Cria uma nova locação
    
    - **cliente_id**: ID do cliente
    - **veiculo_id**: ID do veículo a alugar
    - **data_inicio**: Data/hora do início (ISO format)
    - **data_fim_prevista**: Data/hora do término (ISO format)
    - **quilometragem_inicio**: Quilometragem do veículo no início
    
    Nota: As datas e diárias são calculadas automaticamente
    """
    return LocacaoService.criar_locacao(db, locacao)

@router.get("/{locacao_id}", response_model=LocacaoResponse)
def obter_locacao(locacao_id: int, db: Session = Depends(get_db)):
    """Obtém detalhes de uma locação específica"""
    return LocacaoService.obter_locacao(db, locacao_id)

@router.get("/", response_model=list[LocacaoListResponse])
def listar_locacoes(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    """Lista todas as locações com paginação"""
    return LocacaoService.listar_locacoes(db, skip, limit)

@router.get("/ativas/", response_model=list[LocacaoListResponse])
def listar_locacoes_ativas(
    cliente_id: int = Query(None, description="Filtrar por cliente (opcional)"),
    db: Session = Depends(get_db)
):
    """Lista todas as locações ativas (opcionalmente filtradas por cliente)"""
    return LocacaoService.listar_locacoes_ativas(db, cliente_id)

@router.get("/cliente/{cliente_id}", response_model=list[LocacaoListResponse])
def listar_historico_cliente(
    cliente_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    """Obtém o histórico completo de alugueis de um cliente"""
    return LocacaoService.listar_historico_cliente(db, cliente_id, skip, limit)

@router.post("/{locacao_id}/finalizar", response_model=LocacaoResponse)
def finalizar_locacao(
    locacao_id: int,
    finalizacao: LocacaoFinalize,
    db: Session = Depends(get_db)
):
    """
    Finaliza uma locação ativa
    
    - **quilometragem_fim**: Quilometragem do veículo no término
    - **observacoes**: Observações gerais (opcional)
    """
    return LocacaoService.finalizar_locacao(db, locacao_id, finalizacao)

@router.post("/{locacao_id}/cancelar", response_model=LocacaoResponse)
def cancelar_locacao(locacao_id: int, db: Session = Depends(get_db)):
    """Cancela uma locação ativa (libera o veículo)"""
    return LocacaoService.cancelar_locacao(db, locacao_id)
