# Sistema de Aluguel de Carros - Frontend

Interface gráfica para o sistema de aluguel de carros desenvolvida em HTML5 + JavaScript vanilla.

## Características

- **Interface Responsiva**: Funciona em desktop, tablet e mobile
- **Design Moderno**: Gradientes, animações suaves e ícones intuitivos
- **Funcionalidades Implementadas**:
  - Dashboard com estatísticas
  - Cadastro e gestão de clientes
  - Cadastro e gestão de veículos
  - Gerenciamento de locações (criar, finalizar, cancelar)
  - Histórico de alugueis

## Estrutura

```
frontend/
├── index.html      # Página principal
├── app.js          # Lógica da aplicação
└── README.md       # Este arquivo
```

## Como Usar

1. Abrir `index.html` no navegador
2. Certifique-se de que a API está rodando em `http://localhost:8000`
3. Navegue pelas abas para usar cada funcionalidade

## Integração com API

O frontend faz requisições HTTP para a API em:
- Base URL: `http://localhost:8000/api/v1`

Endpoints utilizados:
- `POST /clientes/` - Criar cliente
- `GET /clientes/` - Listar clientes
- `POST /veiculos/` - Criar veículo
- `GET /veiculos/` - Listar veículos
- `GET /veiculos/disponiveis/` - Listar veículos disponíveis
- `POST /locacoes/` - Criar locação
- `GET /locacoes/` - Listar locações
- `POST /locacoes/{id}/finalizar` - Finalizar locação
- `POST /locacoes/{id}/cancelar` - Cancelar locação
