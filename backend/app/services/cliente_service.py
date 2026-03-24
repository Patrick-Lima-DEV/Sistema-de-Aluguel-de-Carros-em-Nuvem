from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.models import Cliente
from app.schemas import ClienteCreate, ClienteUpdate
from fastapi import HTTPException
import logging

logger = logging.getLogger(__name__)

class ClienteService:
    @staticmethod
    def criar_cliente(db: Session, cliente_data: ClienteCreate) -> Cliente:
        """Cria um novo cliente no banco de dados"""
        try:
            db_cliente = Cliente(**cliente_data.dict())
            db.add(db_cliente)
            db.commit()
            db.refresh(db_cliente)
            logger.info(f"Cliente criado: {db_cliente.id}")
            return db_cliente
        except IntegrityError as e:
            db.rollback()
            if "email" in str(e):
                raise HTTPException(status_code=400, detail="Email já cadastrado")
            elif "cpf" in str(e):
                raise HTTPException(status_code=400, detail="CPF já cadastrado")
            logger.error(f"Erro ao criar cliente: {str(e)}")
            raise HTTPException(status_code=400, detail="Erro ao criar cliente")

    @staticmethod
    def obter_cliente(db: Session, cliente_id: int) -> Cliente:
        """Obtém um cliente pelo ID"""
        cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
        if not cliente:
            logger.warning(f"Cliente não encontrado: {cliente_id}")
            raise HTTPException(status_code=404, detail="Cliente não encontrado")
        return cliente

    @staticmethod
    def listar_clientes(db: Session, skip: int = 0, limit: int = 100):
        """Lista todos os clientes ativos com paginação"""
        return db.query(Cliente).filter(Cliente.ativo == True).offset(skip).limit(limit).all()

    @staticmethod
    def atualizar_cliente(db: Session, cliente_id: int, cliente_data: ClienteUpdate) -> Cliente:
        """Atualiza dados de um cliente"""
        cliente = ClienteService.obter_cliente(db, cliente_id)
        
        dados_atualizacao = cliente_data.dict(exclude_unset=True)
        for campo, valor in dados_atualizacao.items():
            setattr(cliente, campo, valor)
        
        try:
            db.commit()
            db.refresh(cliente)
            logger.info(f"Cliente atualizado: {cliente_id}")
            return cliente
        except IntegrityError as e:
            db.rollback()
            logger.error(f"Erro ao atualizar cliente: {str(e)}")
            raise HTTPException(status_code=400, detail="Erro ao atualizar cliente")

    @staticmethod
    def deletar_cliente(db: Session, cliente_id: int):
        """Desativa um cliente (soft delete)"""
        cliente = ClienteService.obter_cliente(db, cliente_id)
        cliente.ativo = False
        db.commit()
        logger.info(f"Cliente desativado: {cliente_id}")
        return {"mensagem": "Cliente desativado com sucesso"}
