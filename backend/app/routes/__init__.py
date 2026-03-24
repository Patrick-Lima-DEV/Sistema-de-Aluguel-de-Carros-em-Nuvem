from .cliente_routes import router as cliente_router
from .veiculo_routes import router as veiculo_router
from .locacao_routes import router as locacao_router

__all__ = ["cliente_router", "veiculo_router", "locacao_router"]
