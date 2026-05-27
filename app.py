<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>RotaFácil - Motorista</title>
    <style>
        :root {
            --primary: #1e293b;
            --accent: #3b82f6;
            --success: #10b981;
            --danger: #f43f5e;
            --background: #0f172a; /* Fundo Escuro */
            --card-bg: #1e293b;     /* Cards Escuros */
            --text-main: #f8fafc;   /* Texto Claro */
            --text-muted: #94a3b8;
            --border: #334155;
        }

        * { 
            box-sizing: border-box; 
            margin: 0; 
            padding: 0; 
            font-family: system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; 
        }
        
        body { 
            background-color: var(--background); 
            color: var(--text-main); 
            padding: 16px; 
            padding-bottom: 60px;
            font-size: 14px;
        }
        
        .container { max-width: 1040px; margin: 0 auto; }
        
        header { 
            text-align: center; 
            margin-bottom: 24px; 
            background: linear-gradient(135deg, #1e3a8a, #2563eb); 
            color: white; 
            padding: 24px 20px; 
            border-radius: 16px; 
            box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3); 
        }
        
        header h1 { font-size: 24px; font-weight: 800; margin-bottom: 4px; }
        header p { font-size: 13px; opacity: 0.85; }
        
        .card { 
            background: var(--card-bg); 
            padding: 20px; 
            border-radius: 16px; 
            margin-bottom: 20px; 
            border: 1px solid var(--border);
            box-shadow: 0 4px 6px -1px rgba(0,0,0,0.2);
        }
        
        .card h2 { 
            font-size: 15px; 
            font-weight: 700;
            color: #3b82f6; 
            margin-bottom: 16px; 
            border-bottom: 1px solid var(--border); 
            padding-bottom: 10px; 
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        
        .grid-2 { display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; }
        
        .linha-abastecimento { 
            display: grid; 
            grid-template-columns: 2fr 1.2fr 1.2fr 1fr 1fr 1.5fr; 
            gap: 10px; 
            margin-bottom: 14px; 
            align-items: center; 
            background: #1e293b;
            padding: 8px;
            border-radius: 10px;
            border: 1px solid var(--border);
        }
        
        @media (max-width: 850px) { 
            .grid-2 { grid-template-columns: 1fr; } 
            .linha-abastecimento { 
                grid-template-columns: 1fr 1fr; 
                gap: 10px; 
                border: 1px solid var(--border); 
                padding: 14px; 
                background: #0f172a;
            } 
            .linha-abastecimento input:nth-child(1) { grid-column: span 2; }
            .linha-abastecimento .media-individual { grid-column: span 2; }
        }
        
        .form-group { display: flex; flex-direction: column; gap: 6px; }
        label { font-size: 11px; font-weight: 700; color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.3px; }
        
        input { 
            padding: 12px 14px; 
            border: 1px solid var(--border); 
            border-radius: 10px; 
            font-size: 15px; 
            color: var(--text-main);
            background-color: #0f172a; 
            transition: all 0.2s ease;
        }
        
        input:focus {
            outline: none;
            border-color: var(--accent);
            box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.3);
        }
        
        input[readonly] { background-color: #334155; font-weight: 700; color: #cbd5e1; cursor: not-allowed; }
        
        .media-individual { 
            font-size: 13px; 
            font-weight: 700; 
            color: #94a3b8; 
            background: #334155; 
            padding: 11px; 
            border-radius: 10px; 
            text-align: center; 
            border: 1px solid var(--border); 
        }
        
        .btn { 
            background-color: var(--accent); 
            color: white; 
            border: none; 
            padding: 16px; 
            width: 100%; 
            border-radius: 12px; 
            font-size: 16px; 
            font-weight: 700; 
            cursor: pointer; 
            box-shadow: 0 4px 6px -1px rgba(0,0,0,0.3);
            transition: all 0.2s;
        }
        .btn:hover { background-color: #2563eb; transform: translateY(-1px); }
        
        .btn-salvar { background-color: var(--success); }
        .btn-salvar:hover { background-color: #059669; }
        
        .btn-export { background-color: #475569; font-size: 14px; width: auto; padding: 10px 20px; }
        .btn-danger { background-color: var(--danger); padding: 6px 12px; font-size: 12px; width: auto; border-radius: 6px; color: white; border: none; cursor: pointer; font-weight: 600; }
        
        .result-box { 
            background-color: #1e293b; 
            border-left: 4px solid var(--accent); 
            padding: 14px; 
            border-radius: 8px; 
            margin-top: 14px; 
            font-weight: 700; 
            color: #cbd5e1;
        }
        
        /* Card de Destaque do Saldo */
        .card-fechamento {
            background: linear-gradient(to right, #1e293b, #0f172a);
            border: 2px solid var(--accent);
        }
        
        .table-wrapper { overflow-x: auto; background: var(--card-bg); border-radius: 14px; margin-top: 16px; border: 1px solid var(--border); }
        table { width: 100%; border-collapse: collapse; font-size: 14px; min-width: 650px; color: var(--text-main); }
        th, td { padding: 14px 16px; border-bottom: 1px solid var(--border); text-align: left; }
        th { background: #1e293b; color: var(--text-muted); font-weight: 700; font-size: 11px; text-transform: uppercase; }
        
        .labels-abast { display: grid; grid-template-columns: 2fr 1.2fr 1.2fr 1fr 1fr 1.5fr; gap: 10px; margin-bottom: 6px; padding-left: 8px; }
        .labels-abast span { font-size: 11px; font-weight: 700; color: var(--text-muted); text-transform: uppercase; }
        @media (max-width: 850px) { .labels-abast { display: none; } }
        
        .flex-header { display: flex; justify-content: space-between; align-items: center; margin-top: 32px; margin-bottom: 8px; }
    </style>
</head>
<body>

<div class="container">
    <header>
        <h1>🚚 RotaFácil - Motorista</h1>
        <p>Controle Operacional de Trecho e Consumo</p>
    </header>

    <form id="freteForm" oninput="calcularTudo()">
        <!-- 1. Dados da Viagem -->
        <div class="card">
            <h2>📦 1. Rota & Quilometragem</h2>
            <div class="grid-2">
                <div class="form-group"><label>Data da Viagem</label><input type="date" id="dataCarga"></div>
                <div class="form-group"><label>Origem / Destino</label><input type="text" id="rota" placeholder="Ex: Santos x Cuiabá"></div>
                <div class="form-group"><label>Toneladas Carregadas</label><input type="number" id="toneladas" step="0.001" placeholder="0.000"></div>
                <div class="form-group"><label>KM Inicial da Viagem</label><input type="number" id="kmI_Viagem" placeholder="0"></div>
                <div class="form-group"><label>KM Final da Viagem</label><input type="number" id="kmF_Viagem" placeholder="0"></div>
                <div class="form-group"><label>KM Rodado Total</label><input type="text" id="kmRodadoTotal" readonly value="0 KM"></div>
            </div>
        </div>

        <!-- 2. Abastecimentos -->
        <div class="card">
            <h2>⛽ 2. Abastecimentos & Médias</h2>
            
            <div class="labels-abast">
                <span>Posto</span>
                <span>KM Inicial</span>
                <span>KM Final</span>
                <span>Litros</span>
                <span>Preço Litro</span>
                <span>Média do Trecho</span>
            </div>

            <!-- Posto 1 -->
            <div class="linha-abastecimento">
                <input type="text" placeholder="Posto 1" class="p-nome">
                <input type="number" placeholder="KM Inicial" class="p-kmi">
                <input type="number" placeholder="KM Final" class="p-kmf">
                <input type="number" placeholder="Litros" class="p-litros" step="0.01">
                <input type="number" placeholder="Preço" class="p-valor" step="0.001">
                <div class="media-individual p-media">Média: 0,00</div>
            </div>

            <!-- Posto 2 -->
            <div class="linha-abastecimento">
                <input type="text" placeholder="Posto 2" class="p-nome">
                <input type="number" placeholder="KM Inicial" class="p-kmi">
                <input type="number" placeholder="KM Final" class="p-kmf">
                <input type="number" placeholder="Litros" class="p-litros" step="0.01">
                <input type="number" placeholder="Preço" class="p-valor" step="0.001">
                <div class="media-individual p-media">Média: 0,00</div>
            </div>

            <!-- Posto 3 -->
            <div class="linha-abastecimento">
                <input type="text" placeholder="Posto 3" class="p-nome">
                <input type="number" placeholder="KM Inicial" class="p-kmi">
                <input type="number" placeholder="KM Final" class="p-kmf">
                <input type="number" placeholder="Litros" class="p-litros" step="0.01">
                <input type="number" placeholder="Preço" class="p-valor" step="0.001">
                <div class="media-individual p-media">Média: 0,00</div>
            </div>

            <!-- Posto 4 -->
            <div class="linha-abastecimento">
                <input type="text" placeholder="Posto 4" class="p-nome">
                <input type="number" placeholder="KM Inicial" class="p-kmi">
                <input type="number" placeholder="KM Final" class="p-kmf">
                <input type="number" placeholder="Litros" class="p-litros" step="0.01">
                <input type="number" placeholder="Preço" class="p-valor" step="0.001">
                <div class="media-individual p-media">Média: 0,00</div>
            </div>

            <div class="result-box">
                <div id="resDiesel">Total Litros: 0,00 L | Total Gasto: R$ 0,00</div>
            </div>
        </div>

        <!-- 3. Despesas e Valores lançados pelo motorista -->
        <div class="card">
            <h2>🔧 3. Despesas Realizadas & Acerto</h2>
            <div class="grid-2">
                <div class="form-group"><label>Pedágio (R$)</label><input type="number" id="pedagio" step="0.01" placeholder="0,00"></div>
                <div class="form-group"><label>Borracharia (R$)</label><input type="number" id="borracharia" step="0.01" placeholder="0,00"></div>
                <div class="form-group"><label>Manutenção (R$)</label><input type="number" id="manutencao" step="0.01" placeholder="0,00"></div>
                <div class="form-group"><label>Outros Gastos (R$)</label><input type="number" id="outros" step="0.01" placeholder="0,00"></div>
                <div class="form-group"><label>Valor da Comissão Combinada (R$)</label><input type="number" id="valorComissao" step="0.01" placeholder="Ex: 1200.00"></div>
                <div class="form-group"><label>Adiantamento recebido (Vale)</label><input type="number" id="vale" step="0.01" placeholder="0,00"></div>
            </div>
        </div>

        <!-- 4. Fechamento para o Motorista -->
        <div class="card card-fechamento">
            <h2>💰 4. Resumo do Acerto Final</h2>
            <div class="grid-2">
                <div class="form-group"><label>Total de Despesas em Estrada</label><input type="text" id="totalDespesasSoma" readonly value="R$ 0,00"></div>
                <div class="form-group"><label style="color: var(--success);">Saldo que o Motorista vai receber</label><input type="text" id="saldoMoto" readonly value="R$ 0,00" style="font-size: 18px; color: var(--success); border-color: var(--success);"></div>
            </div>
        </div>

        <button type="button" class="btn btn-salvar" onclick="salvarViagem()">💾 Salvar Relatório de Viagem</button>
    </form>

    <!-- Histórico -->
    <div class="history-section">
        <div class="flex-header">
            <h2>📋 Minhas Viagens</h2>
            <button class="btn btn-export" onclick="exportarCSV()">📥 Exportar Viagens (CSV)</button>
        </div>
        <div class="table-wrapper">
            <table id="tabHist">
                <thead>
                    <tr>
                        <th>Data</th>
                        <th>Rota</th>
                        <th>KM Rodado</th>
                        <th>Despesas</th>
                        <th>A Receber</th>
                        <th style="width: 80px; text-align: center;">Ações</th>
                    </tr>
                </thead>
                <tbody></tbody>
            </table>
        </div>
    </div>
</div>

<script>
    const formata = v => v.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });

    function calcularTudo() {
        // KM Viagem
        const kmRodado = (parseFloat(document.getElementById('kmF_Viagem').value) || 0) - (parseFloat(document.getElementById('kmI_Viagem').value) || 0);
        document.getElementById('kmRodadoTotal').value = (kmRodado > 0 ? kmRodado : 0) + " KM";

        // Abastecimentos
        const kmis = document.querySelectorAll('.p-kmi');
        const kmfs = document.querySelectorAll('.p-kmf');
        const lits = document.querySelectorAll('.p-litros');
        const vals = document.querySelectorAll('.p-valor');
        const divsMedia = document.querySelectorAll('.p-media');
        
        let tLitros = 0, tCustoDiesel = 0;

        kmis.forEach((el, i) => {
            const kmi = parseFloat(kmis[i].value) || 0;
            const kmf = parseFloat(kmfs[i].value) || 0;
            const l = parseFloat(lits[i].value) || 0;
            const v = parseFloat(vals[i].value) || 0;

            tLitros += l;
            tCustoDiesel += (l * v);

            if (kmf > kmi && l > 0) {
                const mediaTrecho = (kmf - kmi) / l;
                divsMedia[i].innerText = ${mediaTrecho.toFixed(2)} KM/L;
                divsMedia[i].style.color = "#10b981";
                divsMedia[i].style.background = "#065f46";
                divsMedia[i].style.borderColor = "#10b981";
            } else {
                divsMedia[i].innerText = 0,00;
                divsMedia[i].style.color = "var(--text-muted)";
                divsMedia[i].style.background = "#0f172a";
                divsMedia[i].style.borderColor = "var(--border)";
            }
        });

        document.getElementById('resDiesel').innerText = Total Litros: ${tLitros.toFixed(2)} L | Total Gasto: ${formata(tCustoDiesel)};

        // Despesas Estrada
        const pedagio = parseFloat(document.getElementById('pedagio').value) || 0;
        const borracharia = parseFloat(document.getElementById('borracharia').value) || 0;
        const manutencao = parseFloat(document.getElementById('manutencao').value) || 0;
        const outros = parseFloat(document.getElementById('outros').value) || 0;
        const totalDespesasEstrada = pedagio + borracharia + manutencao + outros;
        document.getElementById('totalDespesasSoma').value = formata(totalDespesasEstrada);

        // Acerto Motorista
        const comissaoTotal = parseFloat(document.getElementById('valorComissao').value) || 0;
        const vale = parseFloat(document.getElementById('vale').value) || 0;
        document.getElementById('saldoMoto').value = formata(comissaoTotal - vale);
    }

    function salvarViagem() {
        if(!document.getElementById('dataCarga').value || !document.getElementById('rota').value) {
            alert('Preencha a Data e a Rota para salvar.');
            return;
        }

        const v = {
            id: Date.now(),
            data: document.getElementById('dataCarga').value,
            rota: document.getElementById('rota').value,
            km: document.getElementById('kmRodadoTotal').value,
            despesas: document.getElementById('totalDespesasSoma').value,
            receber: document.getElementById('saldoMoto').value
        };
        const viagens = JSON.parse(localStorage.getItem('viagens_moto') || '[]');
        viagens.push(v);
        localStorage.setItem('viagens_moto', JSON.stringify(viagens));
        render();
        document.getElementById('freteForm').reset();
        calcularTudo();
        alert('Viagem salva com sucesso!');
    }

    function render() {
        const tbody = document.querySelector('#tabHist tbody');
        tbody.innerHTML = '';
        const viagens = JSON.parse(localStorage.getItem('viagens_moto') || '[]');
        viagens.reverse().forEach(v => {
            const dataBr = v.data.split('-').reverse().join('/');
            tbody.innerHTML += `<tr>
                <td style="font-weight: 600;">${dataBr}</td>
                <td>${v.rota}</td>
                <td>${v.km}</td>
                <td style="color: var(--danger);">${v.despesas}</td>
                <td style="font-weight: 700; color: var(--success);">${v.receber}</td>
                <td style="text-align: center;"><button class="btn-danger" onclick="excluir(${v.id})">X</button></td>
            </tr>`;
        });
    }

    function excluir(id) { 
        if(confirm('Deseja excluir este registro?')) {
            let v = JSON.parse(localStorage.getItem('viagens_moto')).filter(x => x.id !== id);
            localStorage.setItem('viagens_moto', JSON.stringify(v)); 
            render(); 
        }
    }

    function exportarCSV() {
        const v = JSON.parse(localStorage.getItem('viagens_moto') || '[]');
        let csv = 'Data;Rota;KM Total;Despesas Estrada;Saldo a Receber\n';
        v.forEach(x => {
            const dataBr = x.data.split('-').reverse().join('/');
            csv += ${dataBr};${x.rota};${x.km};${x.despesas};${x.receber}\n;
        });
        const blob = new Blob(["\ufeff" + csv], { type: 'text/csv;charset=utf-8;' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url; a.download = "minhas_viagens_motorista.csv"; a.click();
    }

    window.onload = render;
</script>
</body>
</html>
