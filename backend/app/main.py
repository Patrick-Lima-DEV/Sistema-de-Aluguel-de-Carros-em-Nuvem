from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi
from app.core import settings, setup_logging, setup_cors, setup_middleware
from app.models.database import Base, engine
from app.routes import cliente_router, veiculo_router, locacao_router

# Setup logging
setup_logging()

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Sistema de Aluguel de Carros - API REST",
)

# Setup CORS
setup_cors(app, settings.cors_origins)

# Setup middleware
setup_middleware(app)

# Include routers
app.include_router(cliente_router, prefix=settings.api_prefix)
app.include_router(veiculo_router, prefix=settings.api_prefix)
app.include_router(locacao_router, prefix=settings.api_prefix)

@app.get("/")
def read_root():
    """Root endpoint - Health check"""
    return {
        "mensagem": "Bem-vindo ao Sistema de Aluguel de Carros",
        "versao": settings.app_version,
        "status": "Online",
        "documentacao": "/docs",
        "endpoints": {
            "clientes": f"{settings.api_prefix}/clientes/",
            "veiculos": f"{settings.api_prefix}/veiculos/",
            "locacoes": f"{settings.api_prefix}/locacoes/"
        }
    }

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}

# Custom OpenAPI
def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title="Car Rental System API",
        version="1.0.0",
        description="API REST completa para sistema de aluguel de carros",
        routes=app.routes,
    )
    openapi_schema["info"]["x-logo"] = {
        "url": "https://fastapi.tiangolo.com/img/logo-margin/logo-teal.png"
    }
    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=settings.debug)
