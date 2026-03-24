from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class VeiculoBase(BaseModel):
    marca: str = Field(..., min_length=2, max_length=100)
    modelo: str = Field(..., min_length=2, max_length=100)
    ano: int = Field(..., ge=1900, le=2100)
    placa: str = Field(..., pattern=r"^[A-Z]{3}-?\d{4}$")
    cor: str = Field(..., min_length=3, max_length=50)
    tipo: str = Field(..., min_length=3, max_length=50)
    diaria_preco: float = Field(..., gt=0)
    combustivel: str = Field(default="Gasolina")

class VeiculoCreate(VeiculoBase):
    pass

class VeiculoUpdate(BaseModel):
    marca: Optional[str] = Field(None, min_length=2, max_length=100)
    modelo: Optional[str] = Field(None, min_length=2, max_length=100)
    diaria_preco: Optional[float] = Field(None, gt=0)
    cor: Optional[str] = Field(None, min_length=3, max_length=50)

class VeiculoResponse(VeiculoBase):
    id: int
    status: str
    quilometragem: int
    ativo: bool
    criado_em: datetime
    atualizado_em: datetime

    class Config:
        from_attributes = True

class VeiculoDisponibleResponse(BaseModel):
    id: int
    marca: str
    modelo: str
    ano: int
    placa: str
    cor: str
    tipo: str
    diaria_preco: float
    quilometragem: int

    class Config:
        from_attributes = True
