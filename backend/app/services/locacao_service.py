from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from app.models import Locacao, Cliente, Veiculo, StatusLocacao, StatusVeiculo
from app.schemas import LocacaoCreate, LocacaoFinalize
from app.services.cliente_service import ClienteService
from app.services.veiculo_service import VeiculoService
from fastapi import HTTPException
import logging

logger = logging.getLogger(__name__)

class LocacaoService:
    @staticmethod
    def criar_locacao(db: Session, locacao_data: LocacaoCreate) -> Locacao:
        """Cria uma nova locação"""
        # Validar cliente
        cliente = ClienteService.obter_cliente(db, locacao_data.cliente_id)
        
        # Validar veículo
        veiculo = VeiculoService.obter_veiculo(db, locacao_data.veiculo_id)
        
        # Verificar disponibilidade
        if veiculo.status != StatusVeiculo.DISPONIVEL:
            raise HTTPException(
                status_code=400,
                detail=f"Veículo não disponível. Status atual: {veiculo.status}"
            )
        
        # Validar datas
        if locacao_data.data_fim_prevista <= locacao_data.data_inicio:
            raise HTTPException(status_code=400, detail="Data final deve ser posterior à data inicial")
        
        # Calcular diárias
        diferenca = locacao_data.data_fim_prevista - locacao_data.data_inicio
        diarias = diferenca.days + 1
        valor_total = diarias * veiculo.diaria_preco
        
        try:
            db_locacao = Locacao(
                cliente_id=locacao_data.cliente_id,
                veiculo_id=locacao_data.veiculo_id,
                data_inicio=locacao_data.data_inicio,
                data_fim_prevista=locacao_data.data_fim_prevista,
                diarias=diarias,
                valor_diaria=veiculo.diaria_preco,
                valor_total=valor_total,
                quilometragem_inicio=locacao_data.quilometragem_inicio,
                status=StatusLocacao.ATIVA
            )
            
            # Atualizar status do veículo
            veiculo.status = StatusVeiculo.ALUGADO
            
            db.add(db_locacao)
            db.commit()
            db.refresh(db_locacao)
            logger.info(f"Locação criada: {db_locacao.id}")
            return db_locacao
        except Exception as e:
            db.rollback()
            logger.error(f"Erro ao criar locação: {str(e)}")
            raise HTTPException(status_code=400, detail="Erro ao criar locação")

    @staticmethod
    def obter_locacao(db: Session, locacao_id: int) -> Locacao:
        """Obtém uma locação pelo ID"""
        locacao = db.query(Locacao).filter(Locacao.id == locacao_id).first()
        if not locacao:
            logger.warning(f"Locação não encontrada: {locacao_id}")
            raise HTTPException(status_code=404, detail="Locação não encontrada")
        return locacao

    @staticmethod
    def listar_locacoes(db: Session, skip: int = 0, limit: int = 100):
        """Lista todas as locações"""
        return db.query(Locacao).offset(skip).limit(limit).all()

    @staticmethod
    def listar_locacoes_ativas(db: Session, cliente_id: int = None):
        """Lista todas as locações ativas (opcionalmente filtradas por cliente)"""
        query = db.query(Locacao).filter(Locacao.status == StatusLocacao.ATIVA)
        if cliente_id:
            query = query.filter(Locacao.cliente_id == cliente_id)
        return query.all()

    @staticmethod
    def listar_historico_cliente(db: Session, cliente_id: int, skip: int = 0, limit: int = 100):
        """Obtém o histórico de alugueis de um cliente"""
        ClienteService.obter_cliente(db, cliente_id)  # Validar cliente
        return db.query(Locacao).filter(
            Locacao.cliente_id == cliente_id
        ).offset(skip).limit(limit).all()

    @staticmethod
    def finalizar_locacao(db: Session, locacao_id: int, finalizacao_data: LocacaoFinalize) -> Locacao:
        """Finaliza uma locação e libera o veículo"""
        locacao = LocacaoService.obter_locacao(db, locacao_id)
        
        if locacao.status != StatusLocacao.ATIVA:
            raise HTTPException(
                status_code=400,
                detail=f"Locação não pode ser finalizada. Status atual: {locacao.status}"
            )
        
        # Atualizar locação
        locacao.data_fim_real = datetime.utcnow()
        locacao.quilometragem_fim = finalizacao_data.quilometragem_fim
        locacao.observacoes = finalizacao_data.observacoes
        locacao.status = StatusLocacao.CONCLUIDA
        
        # Liberar veículo
        veiculo = VeiculoService.obter_veiculo(db, locacao.veiculo_id)
        veiculo.status = StatusVeiculo.DISPONIVEL
        veiculo.quilometragem = finalizacao_data.quilometragem_fim
        
        try:
            db.commit()
            db.refresh(locacao)
            logger.info(f"Locação finalizada: {locacao_id}")
            return locacao
        except Exception as e:
            db.rollback()
            logger.error(f"Erro ao finalizar locação: {str(e)}")
            raise HTTPException(status_code=400, detail="Erro ao finalizar locação")

    @staticmethod
    def cancelar_locacao(db: Session, locacao_id: int) -> Locacao:
        """Cancela uma locação ativa"""
        locacao = LocacaoService.obter_locacao(db, locacao_id)
        
        if locacao.status != StatusLocacao.ATIVA:
            raise HTTPException(
                status_code=400,
                detail=f"Apenas locações ativas podem ser canceladas"
            )
        
        locacao.status = StatusLocacao.CANCELADA
        
        # Liberar veículo
        veiculo = VeiculoService.obter_veiculo(db, locacao.veiculo_id)
        veiculo.status = StatusVeiculo.DISPONIVEL
        
        try:
            db.commit()
            db.refresh(locacao)
            logger.info(f"Locação cancelada: {locacao_id}")
            return locacao
        except Exception as e:
            db.rollback()
            logger.error(f"Erro ao cancelar locação: {str(e)}")
            raise HTTPException(status_code=400, detail="Erro ao cancelar locação")
