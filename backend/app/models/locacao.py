from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey, Boolean, Enum, Date
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base
import enum

class StatusLocacao(str, enum.Enum):
    ATIVA = "ativa"
    CONCLUIDA = "concluida"
    CANCELADA = "cancelada"

class Locacao(Base):
    __tablename__ = "locacoes"

    id = Column(Integer, primary_key=True, index=True)
    cliente_id = Column(Integer, ForeignKey("clientes.id"), nullable=False, index=True)
    veiculo_id = Column(Integer, ForeignKey("veiculos.id"), nullable=False, index=True)
    
    data_inicio = Column(DateTime, nullable=False)
    data_fim_prevista = Column(DateTime, nullable=False)
    data_fim_real = Column(DateTime, nullable=True)
    
    diarias = Column(Integer, nullable=False)
    valor_diaria = Column(Float, nullable=False)
    valor_total = Column(Float, nullable=False)
    
    quilometragem_inicio = Column(Integer, nullable=False)
    quilometragem_fim = Column(Integer, nullable=True)
    
    status = Column(Enum(StatusLocacao), default=StatusLocacao.ATIVA)
    observacoes = Column(String(500), nullable=True)
    
    criado_em = Column(DateTime, default=datetime.utcnow)
    atualizado_em = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relacionamentos
    cliente = relationship("Cliente", back_populates="locacoes")
    veiculo = relationship("Veiculo", back_populates="locacoes")

    def __repr__(self):
        return f"<Locacao(id={self.id}, cliente_id={self.cliente_id}, veiculo_id={self.veiculo_id}, status={self.status})>"
