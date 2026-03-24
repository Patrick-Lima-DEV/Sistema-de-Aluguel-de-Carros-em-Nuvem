from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.models import Veiculo, StatusVeiculo
from app.schemas import VeiculoCreate, VeiculoUpdate
from fastapi import HTTPException
import logging

logger = logging.getLogger(__name__)

class VeiculoService:
    @staticmethod
    def criar_veiculo(db: Session, veiculo_data: VeiculoCreate) -> Veiculo:
        """Cria um novo veículo"""
        try:
            db_veiculo = Veiculo(**veiculo_data.dict())
            db.add(db_veiculo)
            db.commit()
            db.refresh(db_veiculo)
            logger.info(f"Veículo criado: {db_veiculo.id}")
            return db_veiculo
        except IntegrityError as e:
            db.rollback()
            if "placa" in str(e):
                raise HTTPException(status_code=400, detail="Placa já cadastrada")
            logger.error(f"Erro ao criar veículo: {str(e)}")
            raise HTTPException(status_code=400, detail="Erro ao criar veículo")

    @staticmethod
    def obter_veiculo(db: Session, veiculo_id: int) -> Veiculo:
        """Obtém um veículo pelo ID"""
        veiculo = db.query(Veiculo).filter(Veiculo.id == veiculo_id).first()
        if not veiculo:
            logger.warning(f"Veículo não encontrado: {veiculo_id}")
            raise HTTPException(status_code=404, detail="Veículo não encontrado")
        return veiculo

    @staticmethod
    def listar_veiculos(db: Session, skip: int = 0, limit: int = 100):
        """Lista todos os veículos ativos"""
        return db.query(Veiculo).filter(Veiculo.ativo == True).offset(skip).limit(limit).all()

    @staticmethod
    def listar_veiculos_disponiveis(db: Session):
        """Lista apenas veículos disponíveis para aluguel"""
        return db.query(Veiculo).filter(
            Veiculo.ativo == True,
            Veiculo.status == StatusVeiculo.DISPONIVEL
        ).all()

    @staticmethod
    def atualizar_veiculo(db: Session, veiculo_id: int, veiculo_data: VeiculoUpdate) -> Veiculo:
        """Atualiza dados de um veículo"""
        veiculo = VeiculoService.obter_veiculo(db, veiculo_id)
        
        dados_atualizacao = veiculo_data.dict(exclude_unset=True)
        for campo, valor in dados_atualizacao.items():
            setattr(veiculo, campo, valor)
        
        try:
            db.commit()
            db.refresh(veiculo)
            logger.info(f"Veículo atualizado: {veiculo_id}")
            return veiculo
        except IntegrityError as e:
            db.rollback()
            logger.error(f"Erro ao atualizar veículo: {str(e)}")
            raise HTTPException(status_code=400, detail="Erro ao atualizar veículo")

    @staticmethod
    def atualizar_status_veiculo(db: Session, veiculo_id: int, novo_status: StatusVeiculo) -> Veiculo:
        """Atualiza o status de um veículo"""
        veiculo = VeiculoService.obter_veiculo(db, veiculo_id)
        veiculo.status = novo_status
        db.commit()
        db.refresh(veiculo)
        logger.info(f"Status do veículo {veiculo_id} atualizado para {novo_status}")
        return veiculo

    @staticmethod
    def deletar_veiculo(db: Session, veiculo_id: int):
        """Desativa um veículo (soft delete)"""
        veiculo = VeiculoService.obter_veiculo(db, veiculo_id)
        veiculo.ativo = False
        db.commit()
        logger.info(f"Veículo desativado: {veiculo_id}")
        return {"mensagem": "Veículo desativado com sucesso"}
