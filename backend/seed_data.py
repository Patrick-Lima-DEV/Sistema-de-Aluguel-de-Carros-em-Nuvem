"""
Script para popular banco de dados com dados de exemplo

Executar com:
python backend/seed_data.py
"""

from app.models.database import SessionLocal, Base, engine
from app.models.cliente import Cliente
from app.models.veiculo import Veiculo, StatusVeiculo
from app.models.locacao import Locacao, StatusLocacao
from datetime import datetime, timedelta


def seed_database():
    """Popula o banco com dados de exemplo"""
    
    # Criar tabelas
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        # Verificar se já há dados
        if db.query(Cliente).first() is not None:
            print("Base de dados já contém dados. Abortando.")
            return
        
        # ==================== CLIENTES ====================
        clientes = [
            Cliente(
                nome="João Silva",
                email="joao.silva@email.com",
                telefone="(11) 98765-4321",
                cpf="123.456.789-10",
                endereco="Rua das Flores 123, São Paulo - SP"
            ),
            Cliente(
                nome="Maria Santos",
                email="maria.santos@email.com",
                telefone="(11) 97777-8888",
                cpf="987.654.321-09",
                endereco="Av. Paulista 1000, São Paulo - SP"
            ),
            Cliente(
                nome="Carlos Oliveira",
                email="carlos.oliveira@email.com",
                telefone="(21) 99999-5555",
                cpf="456.789.123-45",
                endereco="Rua do Ouvidor 50, Rio de Janeiro - RJ"
            ),
            Cliente(
                nome="Ana Costa",
                email="ana.costa@email.com",
                telefone="(31) 99988-7766",
                cpf="789.123.456-78",
                endereco="Av. Getúlio Vargas 2000, Belo Horizonte - MG"
            ),
        ]
        db.add_all(clientes)
        db.commit()
        print(f"✓ {len(clientes)} clientes criados")
        
        # ==================== VEÍCULOS ====================
        veiculos = [
            Veiculo(
                marca="Toyota",
                modelo="Corolla",
                ano=2023,
                placa="ABC-1234",
                cor="Branco",
                tipo="Carro",
                diaria_preco=150.00,
                status=StatusVeiculo.DISPONIVEL,
                quilometragem=0,
                combustivel="Gasolina"
            ),
            Veiculo(
                marca="Honda",
                modelo="Civic",
                ano=2022,
                placa="DEF-5678",
                cor="Preto",
                tipo="Carro",
                diaria_preco=180.00,
                status=StatusVeiculo.DISPONIVEL,
                quilometragem=15000,
                combustivel="Gasolina"
            ),
            Veiculo(
                marca="Hyundai",
                modelo="Creta",
                ano=2023,
                placa="GHI-9012",
                cor="Prata",
                tipo="SUV",
                diaria_preco=220.00,
                status=StatusVeiculo.DISPONIVEL,
                quilometragem=5000,
                combustivel="Gasolina"
            ),
            Veiculo(
                marca="Ford",
                modelo="Ranger",
                ano=2022,
                placa="JKL-3456",
                cor="Azul",
                tipo="Caminhonete",
                diaria_preco=250.00,
                status=StatusVeiculo.ALUGADO,
                quilometragem=32000,
                combustivel="Diesel"
            ),
            Veiculo(
                marca="Volkswagen",
                modelo="Gol",
                ano=2021,
                placa="MNO-7890",
                cor="Vermelho",
                tipo="Carro",
                diaria_preco=120.00,
                status=StatusVeiculo.DISPONIVEL,
                quilometragem=45000,
                combustivel="Gasolina"
            ),
            Veiculo(
                marca="Chevrolet",
                modelo="S10",
                ano=2023,
                placa="PQR-1234",
                cor="Branco",
                tipo="Caminhonete",
                diaria_preco=280.00,
                status=StatusVeiculo.DISPONIVEL,
                quilometragem=0,
                combustivel="Diesel"
            ),
        ]
        db.add_all(veiculos)
        db.commit()
        print(f"✓ {len(veiculos)} veículos criados")
        
        # ==================== LOCAÇÕES ====================
        locacoes = [
            Locacao(
                cliente_id=1,
                veiculo_id=4,
                data_inicio=datetime.now() - timedelta(days=2),
                data_fim_prevista=datetime.now() + timedelta(days=3),
                diarias=5,
                valor_diaria=250.00,
                valor_total=1250.00,
                quilometragem_inicio=32000,
                status=StatusLocacao.ATIVA
            ),
            Locacao(
                cliente_id=2,
                veiculo_id=1,
                data_inicio=datetime.now() - timedelta(days=7),
                data_fim_prevista=datetime.now() - timedelta(days=5),
                data_fim_real=datetime.now() - timedelta(days=5),
                diarias=2,
                valor_diaria=150.00,
                valor_total=300.00,
                quilometragem_inicio=0,
                quilometragem_fim=250,
                status=StatusLocacao.CONCLUIDA,
                observacoes="Veículo retornado em perfeito estado"
            ),
            Locacao(
                cliente_id=3,
                veiculo_id=2,
                data_inicio=datetime.now() - timedelta(days=10),
                data_fim_prevista=datetime.now() - timedelta(days=8),
                data_fim_real=datetime.now() - timedelta(days=8),
                diarias=2,
                valor_diaria=180.00,
                valor_total=360.00,
                quilometragem_inicio=15000,
                quilometragem_fim=15450,
                status=StatusLocacao.CONCLUIDA,
                observacoes="Pequeno arranhão na porta frontal"
            ),
        ]
        db.add_all(locacoes)
        db.commit()
        print(f"✓ {len(locacoes)} locações criadas")
        
        print("\n✅ Banco de dados populado com sucesso!")
        print("\nDados criados:")
        print(f"  - {len(clientes)} clientes")
        print(f"  - {len(veiculos)} veículos")
        print(f"  - {len(locacoes)} locações")
        
    except Exception as e:
        print(f"❌ Erro ao popular banco: {str(e)}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
