from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base
import enum

class StatusVeiculo(str, enum.Enum):
    DISPONIVEL = "disponivel"
    ALUGADO = "alugado"
    MANUTENCAO = "manutencao"

class Veiculo(Base):
    __tablename__ = "veiculos"

    id = Column(Integer, primary_key=True, index=True)
    marca = Column(String(100), nullable=False)
    modelo = Column(String(100), nullable=False)
    ano = Column(Integer, nullable=False)
    placa = Column(String(10), unique=True, nullable=False, index=True)
    cor = Column(String(50), nullable=False)
    tipo = Column(String(50), nullable=False)  # Carro, SUV, Caminhonete, etc
    diaria_preco = Column(Float, nullable=False)  # Preço por dia
    status = Column(Enum(StatusVeiculo), default=StatusVeiculo.DISPONIVEL)
    quilometragem = Column(Integer, default=0)
    combustivel = Column(String(20), default="Gasolina")
    ativo = Column(Boolean, default=True)
    criado_em = Column(DateTime, default=datetime.utcnow)
    atualizado_em = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relacionamento
    locacoes = relationship("Locacao", back_populates="veiculo", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Veiculo(id={self.id}, modelo={self.modelo}, placa={self.placa})>"
