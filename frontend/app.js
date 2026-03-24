// Configuração da API
const API_BASE = "http://localhost:8000/api/v1";

// Variável para armazenar ID da locação a ser finalizada
let locacaoEmFinalizacao = null;

// ==================== INICIALIZAÇÃO ====================

document.addEventListener('DOMContentLoaded', function() {
    carregarDashboard();
    configurarFormularios();
    carregarSelects();
});

// ==================== FUNÇÕES GERAIS ====================

function mostrarTab(tabName) {
    // Esconder todas as abas
    const tabs = document.querySelectorAll('.tab-content');
    tabs.forEach(tab => tab.classList.add('hidden'));

    // Mostrar aba selecionada
    document.getElementById(tabName).classList.remove('hidden');

    // Atualizar botões
    const btns = document.querySelectorAll('.tab-btn');
    btns.forEach(btn => btn.classList.remove('active'));
    event.target.classList.add('active');

    // Carregar dados
    if (tabName === 'clientes') carregarClientes();
    else if (tabName === 'veiculos') carregarVeiculos();
    else if (tabName === 'locacoes') carregarLocacoes();
    else if (tabName === 'dashboard') carregarDashboard();
}

function mostrarAlerta(mensagem, tipo = 'info') {
    const alertDiv = document.getElementById('alert');
    alertDiv.textContent = mensagem;
    alertDiv.className = `alert ${tipo}`;
    alertDiv.classList.remove('hidden');

    setTimeout(() => {
        alertDiv.classList.add('hidden');
    }, 4000);
}

function abrirModal(modalId) {
    document.getElementById(modalId).style.display = 'block';
}

function fecharModal(modalId) {
    document.getElementById(modalId).style.display = 'none';
}

// ==================== DASHBOARD ====================

async function carregarDashboard() {
    try {
        const [clientes, veiculos, locacoes] = await Promise.all([
            fetch(`${API_BASE}/clientes?limit=1`).then(r => r.json()),
            fetch(`${API_BASE}/veiculos?limit=1000`).then(r => r.json()),
            fetch(`${API_BASE}/locacoes?limit=1`).then(r => r.json())
        ]);

        // Contar clientes
        const totalClientes = clientes.length > 0 ? clientes[0].id : 0;
        document.getElementById('stat-clientes').textContent = totalClientes;

        // Contar veículos
        const disponiveis = veiculos.filter(v => v.status === 'disponivel').length;
        const alugados = veiculos.filter(v => v.status === 'alugado').length;
        document.getElementById('stat-disponiveis').textContent = disponiveis;
        document.getElementById('stat-alugados').textContent = alugados;

        // Contar locações ativas
        const ativas = locacoes.filter(l => l.status === 'ativa').length;
        document.getElementById('stat-ativas').textContent = ativas;
    } catch (error) {
        console.error('Erro ao carregar dashboard:', error);
    }
}

// ==================== CLIENTES ====================

function configurarFormularios() {
    document.getElementById('form-cliente').addEventListener('submit', async (e) => {
        e.preventDefault();
        const formData = new FormData(e.target);
        const dados = Object.fromEntries(formData);

        try {
            const response = await fetch(`${API_BASE}/clientes/`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(dados)
            });

            if (!response.ok) throw new Error('Erro ao criar cliente');
            
            mostrarAlerta('✅ Cliente cadastrado com sucesso!', 'success');
            e.target.reset();
            carregarClientes();
        } catch (error) {
            mostrarAlerta('❌ Erro ao cadastrar cliente: ' + error.message, 'error');
        }
    });

    document.getElementById('form-veiculo').addEventListener('submit', async (e) => {
        e.preventDefault();
        const formData = new FormData(e.target);
        const dados = Object.fromEntries(formData);
        dados.diaria_preco = parseFloat(dados.diaria_preco);
        dados.ano = parseInt(dados.ano);

        try {
            const response = await fetch(`${API_BASE}/veiculos/`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(dados)
            });

            if (!response.ok) throw new Error('Erro ao criar veículo');
            
            mostrarAlerta('✅ Veículo cadastrado com sucesso!', 'success');
            e.target.reset();
            carregarVeiculos();
        } catch (error) {
            mostrarAlerta('❌ Erro ao cadastrar veículo: ' + error.message, 'error');
        }
    });

    document.getElementById('form-locacao').addEventListener('submit', async (e) => {
        e.preventDefault();
        const formData = new FormData(e.target);
        const dados = Object.fromEntries(formData);
        dados.cliente_id = parseInt(dados.cliente_id);
        dados.veiculo_id = parseInt(dados.veiculo_id);
        dados.quilometragem_inicio = parseInt(dados.quilometragem_inicio);

        try {
            const response = await fetch(`${API_BASE}/locacoes/`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(dados)
            });

            if (!response.ok) throw new Error('Erro ao criar locação');
            
            mostrarAlerta('✅ Locação criada com sucesso!', 'success');
            e.target.reset();
            carregarLocacoes();
            carregarSelects();
        } catch (error) {
            mostrarAlerta('❌ Erro ao criar locação: ' + error.message, 'error');
        }
    });

    document.getElementById('form-finalizar').addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const quilometragem_fim = parseInt(document.getElementById('quilometragem_fim').value);
        const observacoes = document.getElementById('observacoes').value;

        try {
            const response = await fetch(`${API_BASE}/locacoes/${locacaoEmFinalizacao}/finalizar`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ quilometragem_fim, observacoes })
            });

            if (!response.ok) throw new Error('Erro ao finalizar locação');
            
            mostrarAlerta('✅ Locação finalizada com sucesso!', 'success');
            fecharModal('modal-finalizar');
            carregarLocacoes();
            carregarSelects();
            e.target.reset();
        } catch (error) {
            mostrarAlerta('❌ Erro ao finalizar locação: ' + error.message, 'error');
        }
    });
}

async function carregarClientes() {
    try {
        const response = await fetch(`${API_BASE}/clientes/`);
        const clientes = await response.json();

        const tbody = document.querySelector('#tabela-clientes tbody');
        tbody.innerHTML = '';

        if (clientes.length === 0) {
            tbody.innerHTML = '<tr><td colspan="6" class="empty-state">Nenhum cliente cadastrado</td></tr>';
            return;
        }

        clientes.forEach(cliente => {
            const row = document.createElement('tr');
            row.innerHTML = `
                <td>${cliente.id}</td>
                <td>${cliente.nome}</td>
                <td>${cliente.email}</td>
                <td>${cliente.telefone}</td>
                <td>${cliente.cpf}</td>
                <td>
                    <div class="action-buttons">
                        <button class="btn-small btn-success" onclick="abrirHistorico(${cliente.id})">Histórico</button>
                    </div>
                </td>
            `;
            tbody.appendChild(row);
        });
    } catch (error) {
        console.error('Erro ao carregar clientes:', error);
        mostrarAlerta('❌ Erro ao carregar clientes', 'error');
    }
}

// ==================== VEÍCULOS ====================

async function carregarVeiculos() {
    try {
        const response = await fetch(`${API_BASE}/veiculos/`);
        const veiculos = await response.json();

        const tbody = document.querySelector('#tabela-veiculos tbody');
        tbody.innerHTML = '';

        if (veiculos.length === 0) {
            tbody.innerHTML = '<tr><td colspan="8" class="empty-state">Nenhum veículo cadastrado</td></tr>';
            return;
        }

        veiculos.forEach(veiculo => {
            const row = document.createElement('tr');
            const statusClass = veiculo.status === 'disponivel' ? 'disponivel' : 'alugado';
            const statusText = veiculo.status === 'disponivel' ? 'Disponível' : 'Alugado';

            row.innerHTML = `
                <td>${veiculo.id}</td>
                <td>${veiculo.marca}</td>
                <td>${veiculo.modelo}</td>
                <td>${veiculo.placa}</td>
                <td>${veiculo.tipo}</td>
                <td>R$ ${veiculo.diaria_preco.toFixed(2)}</td>
                <td><span class="status ${statusClass}">${statusText}</span></td>
                <td>
                    <div class="action-buttons">
                        <button class="btn-small btn-success" onclick="abrirDetalheVeiculo(${veiculo.id})">Detalhes</button>
                    </div>
                </td>
            `;
            tbody.appendChild(row);
        });
    } catch (error) {
        console.error('Erro ao carregar veículos:', error);
        mostrarAlerta('❌ Erro ao carregar veículos', 'error');
    }
}

// ==================== LOCAÇÕES ====================

async function carregarLocacoes() {
    try {
        const response = await fetch(`${API_BASE}/locacoes/`);
        const locacoes = await response.json();

        const tbody = document.querySelector('#tabela-locacoes tbody');
        tbody.innerHTML = '';

        if (locacoes.length === 0) {
            tbody.innerHTML = '<tr><td colspan="9" class="empty-state">Nenhuma locação registrada</td></tr>';
            return;
        }

        for (const locacao of locacoes) {
            const cliente = await fetch(`${API_BASE}/clientes/${locacao.cliente_id}`).then(r => r.json());
            const veiculo = await fetch(`${API_BASE}/veiculos/${locacao.veiculo_id}`).then(r => r.json());

            const row = document.createElement('tr');
            const statusClass = locacao.status === 'ativa' ? 'ativa' : (locacao.status === 'concluida' ? 'concluida' : 'cancelada');
            const dataInicio = new Date(locacao.data_inicio).toLocaleDateString('pt-BR');
            const dataFim = new Date(locacao.data_fim_prevista).toLocaleDateString('pt-BR');

            let acoes = '';
            if (locacao.status === 'ativa') {
                acoes = `<button class="btn-small btn-danger" onclick="abrirFinalizarLocacao(${locacao.id})">Finalizar</button>
                         <button class="btn-small btn-danger" onclick="cancelarLocacao(${locacao.id})">Cancelar</button>`;
            }

            row.innerHTML = `
                <td>${locacao.id}</td>
                <td>${cliente.nome}</td>
                <td>${veiculo.marca} ${veiculo.modelo}</td>
                <td>${dataInicio}</td>
                <td>${dataFim}</td>
                <td>${locacao.diarias}</td>
                <td>R$ ${locacao.valor_total.toFixed(2)}</td>
                <td><span class="status ${statusClass}">${locacao.status}</span></td>
                <td>
                    <div class="action-buttons">
                        ${acoes}
                    </div>
                </td>
            `;
            tbody.appendChild(row);
        }
    } catch (error) {
        console.error('Erro ao carregar locações:', error);
        mostrarAlerta('❌ Erro ao carregar locações', 'error');
    }
}

async function carregarSelects() {
    try {
        // Carregar clientes
        const clientesRes = await fetch(`${API_BASE}/clientes/`);
        const clientes = await clientesRes.json();
        const selectCliente = document.getElementById('select-cliente');
        selectCliente.innerHTML = '<option value="">Selecione um cliente...</option>';
        clientes.forEach(c => {
            const option = document.createElement('option');
            option.value = c.id;
            option.textContent = c.nome;
            selectCliente.appendChild(option);
        });

        // Carregar veículos disponíveis
        const veiculosRes = await fetch(`${API_BASE}/veiculos/disponiveis/`);
        const veiculos = await veiculosRes.json();
        const selectVeiculo = document.getElementById('select-veiculo');
        selectVeiculo.innerHTML = '<option value="">Selecione um veículo...</option>';
        veiculos.forEach(v => {
            const option = document.createElement('option');
            option.value = v.id;
            option.textContent = `${v.marca} ${v.modelo} - R$ ${v.diaria_preco.toFixed(2)}/dia`;
            selectVeiculo.appendChild(option);
        });
    } catch (error) {
        console.error('Erro ao carregar selects:', error);
    }
}

function abrirFinalizarLocacao(locacaoId) {
    locacaoEmFinalizacao = locacaoId;
    abrirModal('modal-finalizar');
}

async function cancelarLocacao(locacaoId) {
    if (!confirm('Tem certeza que deseja cancelar esta locação?')) return;

    try {
        const response = await fetch(`${API_BASE}/locacoes/${locacaoId}/cancelar`, {
            method: 'POST'
        });

        if (!response.ok) throw new Error('Erro ao cancelar locação');
        
        mostrarAlerta('✅ Locação cancelada com sucesso!', 'success');
        carregarLocacoes();
        carregarSelects();
    } catch (error) {
        mostrarAlerta('❌ Erro ao cancelar locação: ' + error.message, 'error');
    }
}

function abrirHistorico(clienteId) {
    alert('Exibindo histórico do cliente ' + clienteId + '\n(Funcionalidade em desenvolvimento)');
}

function abrirDetalheVeiculo(veiculoId) {
    alert('Exibindo detalhes do veículo ' + veiculoId + '\n(Funcionalidade em desenvolvimento)');
}
