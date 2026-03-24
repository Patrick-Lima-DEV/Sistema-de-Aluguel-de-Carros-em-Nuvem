from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional

class ClienteBase(BaseModel):
    nome: str = Field(..., min_length=3, max_length=255)
    email: EmailStr
    telefone: str = Field(..., min_length=10, max_length=20)
    cpf: str = Field(..., pattern=r"^\d{3}\.\d{3}\.\d{3}-\d{2}$")
    endereco: str = Field(..., min_length=5, max_length=500)

class ClienteCreate(ClienteBase):
    pass

class ClienteUpdate(BaseModel):
    nome: Optional[str] = Field(None, min_length=3, max_length=255)
    email: Optional[EmailStr] = None
    telefone: Optional[str] = Field(None, min_length=10, max_length=20)
    endereco: Optional[str] = Field(None, min_length=5, max_length=500)

class ClienteResponse(ClienteBase):
    id: int
    ativo: bool
    criado_em: datetime
    atualizado_em: datetime

    class Config:
        from_attributes = True

class ClienteListResponse(BaseModel):
    id: int
    nome: str
    email: str
    telefone: str
    ativo: bool

    class Config:
        from_attributes = True
