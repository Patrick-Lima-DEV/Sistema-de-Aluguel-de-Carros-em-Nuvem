from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.models.database import get_db
from app.schemas import VeiculoCreate, VeiculoResponse, VeiculoUpdate, VeiculoDisponibleResponse
from app.services import VeiculoService
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/veiculos", tags=["Veículos"])

@router.post("/", response_model=VeiculoResponse, status_code=201)
def criar_veiculo(veiculo: VeiculoCreate, db: Session = Depends(get_db)):
    """
    Cria um novo veículo no sistema
    
    - **marca**: Marca do veículo (mín. 2 caracteres)
    - **modelo**: Modelo do veículo (mín. 2 caracteres)
    - **ano**: Ano de fabricação (1900-2100)
    - **placa**: Placa do veículo (formato: XXX-XXXX ou XXXXXX)
    - **cor**: Cor do veículo
    - **tipo**: Tipo (Carro, SUV, Caminhonete, etc)
    - **diaria_preco**: Preço da diária (> 0)
    - **combustivel**: Tipo de combustível
    """
    return VeiculoService.criar_veiculo(db, veiculo)

@router.get("/{veiculo_id}", response_model=VeiculoResponse)
def obter_veiculo(veiculo_id: int, db: Session = Depends(get_db)):
    """Obtém detalhes de um veículo específico"""
    return VeiculoService.obter_veiculo(db, veiculo_id)

@router.get("/", response_model=list[VeiculoResponse])
def listar_veiculos(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    """Lista todos os veículos cadastrados com paginação"""
    return VeiculoService.listar_veiculos(db, skip, limit)

@router.get("/disponiveis/", response_model=list[VeiculoDisponibleResponse])
def listar_veiculos_disponiveis(db: Session = Depends(get_db)):
    """Lista apenas veículos disponíveis para aluguel"""
    return VeiculoService.listar_veiculos_disponiveis(db)

@router.put("/{veiculo_id}", response_model=VeiculoResponse)
def atualizar_veiculo(
    veiculo_id: int,
    veiculo: VeiculoUpdate,
    db: Session = Depends(get_db)
):
    """Atualiza dados de um veículo (apenas campos fornecidos)"""
    return VeiculoService.atualizar_veiculo(db, veiculo_id, veiculo)

@router.delete("/{veiculo_id}")
def deletar_veiculo(veiculo_id: int, db: Session = Depends(get_db)):
    """Desativa um veículo (soft delete)"""
    return VeiculoService.deletar_veiculo(db, veiculo_id)
