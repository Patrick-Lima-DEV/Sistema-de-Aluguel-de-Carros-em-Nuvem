from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class LocacaoBase(BaseModel):
    cliente_id: int = Field(..., gt=0)
    veiculo_id: int = Field(..., gt=0)
    data_inicio: datetime
    data_fim_prevista: datetime
    quilometragem_inicio: int = Field(..., ge=0)

class LocacaoCreate(LocacaoBase):
    pass

class LocacaoFinalize(BaseModel):
    quilometragem_fim: int = Field(..., ge=0)
    observacoes: Optional[str] = Field(None, max_length=500)

class LocacaoResponse(BaseModel):
    id: int
    cliente_id: int
    veiculo_id: int
    data_inicio: datetime
    data_fim_prevista: datetime
    data_fim_real: Optional[datetime]
    diarias: int
    valor_diaria: float
    valor_total: float
    quilometragem_inicio: int
    quilometragem_fim: Optional[int]
    status: str
    observacoes: Optional[str]
    criado_em: datetime
    atualizado_em: datetime

    class Config:
        from_attributes = True

class LocacaoListResponse(BaseModel):
    id: int
    cliente_id: int
    veiculo_id: int
    data_inicio: datetime
    data_fim_prevista: datetime
    diarias: int
    valor_total: float
    status: str

    class Config:
        from_attributes = True
