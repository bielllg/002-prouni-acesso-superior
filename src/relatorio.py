"""Gera relatorio.html (arquivo único, sem internet) a partir de dados/tratado/bolsas.csv.

Uso (na pasta do projeto): python src/relatorio.py
"""
import collections
import csv
import json

from analise import ENTRADA, LUGARES, RAIZ

SAIDA = RAIZ / "relatorio.html"

PAGINA = """<!doctype html>
<html lang="pt-BR">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ProUni 2016–2020: modalidade e tipo de bolsa</title>
<style>
  :root { --tinta: #14213d; --fraca: #5b6478; --borda: #e3e7ee; --azul: #2a78d6; }
  * { box-sizing: border-box; }
  body { margin: 0; font: 16px/1.55 system-ui, "Segoe UI", sans-serif; color: var(--tinta); background: #f2f4f8; }
  header { background: linear-gradient(135deg, #14213d, #1f5aa6); color: #fff; padding: 40px 16px 72px; }
  header > div, main { max-width: 1040px; margin: 0 auto; }
  h1 { margin: 0 0 8px; font-size: clamp(26px, 5vw, 38px); line-height: 1.2; }
  header p { margin: 0; max-width: 62ch; color: #dbe6f7; }
  main { padding: 0 16px 40px; }
  .cartao, figure, form { background: #fff; border: 1px solid var(--borda); border-radius: 12px; box-shadow: 0 4px 16px rgb(20 33 61 / .07); }
  form { display: flex; flex-wrap: wrap; gap: 16px; margin-top: -40px; padding: 16px 20px; }
  label { display: grid; gap: 4px; flex: 1 1 200px; font-size: 12px; font-weight: 600; text-transform: uppercase; letter-spacing: .05em; color: var(--fraca); }
  select { font: inherit; font-size: 15px; text-transform: none; letter-spacing: 0; color: var(--tinta); background: #fff; border: 1px solid #c5ccd8; border-radius: 8px; padding: 8px 10px; }
  select:focus-visible { outline: 3px solid var(--azul); outline-offset: 1px; }
  h2 { font-size: 20px; margin: 32px 0 12px; }
  #graficos { display: grid; grid-template-columns: repeat(auto-fit, minmax(290px, 1fr)); gap: 16px; }
  figure { margin: 0; padding: 16px 12px 8px; }
  figcaption { font-weight: 600; margin: 0 4px 8px; }
  svg { display: block; width: 100%; height: auto; font-size: 11px; fill: var(--tinta); }
  .cartao { margin-top: 16px; padding: 8px 12px; overflow-x: auto; }
  table { border-collapse: collapse; width: 100%; font-variant-numeric: tabular-nums; }
  th, td { border-bottom: 1px solid var(--borda); padding: 10px 8px; text-align: right; white-space: nowrap; }
  th { font-size: 13px; color: var(--fraca); }
  tr:last-child td { border-bottom: 0; }
  th:first-child, td:first-child { text-align: left; }
  a { color: #1b62b5; }
  .nota { color: var(--fraca); font-size: 14px; }
</style>
<header><div>
<h1>ProUni 2016–2020</h1>
<p>Como mudaram as bolsas concedidas por modalidade e tipo no Brasil, em Minas Gerais e em Belo Horizonte?</p>
</div></header>
<main>
<form>
  <label>Modalidade<select id="modalidade"><option value="">Todas</option><option>Presencial</option><option>EAD</option></select></label>
  <label>Tipo de bolsa<select id="tipo"><option value="">Todos</option><option>Integral</option><option>Parcial</option></select></label>
  <label>Mostrar<select id="medida"><option value="n">Quantidade de bolsas</option><option value="p">Participação no total do lugar</option></select></label>
</form>
<h2 id="titulo" aria-live="polite"></h2>
<div id="graficos"></div>
<p class="nota" id="escala"></p>
<div class="cartao"><table id="tabela"></table></div>
<p class="nota">Fonte: MEC, <a href="https://dados.gov.br/dados/conjuntos-dados/mec-prouni">Bolsas concedidas e perfil dos beneficiários do ProUni</a>, 2016–2020, licença ODbL.
Minas Gerais e Belo Horizonte indicam onde o beneficiário mora, não onde fica a instituição. São bolsas concedidas, não ofertadas nem candidatos.
O estudo é descritivo e não explica as causas das mudanças.</p>
</main>
<script>
const DADOS = __DADOS__;
const ANOS = [2016, 2017, 2018, 2019, 2020];
const campo = id => document.getElementById(id);

function serie(lugar) {
  const m = campo('modalidade').value, t = campo('tipo').value, percentual = campo('medida').value === 'p';
  return ANOS.map(ano => {
    let parte = 0, total = 0;
    for (const [chave, n] of Object.entries(DADOS[lugar][ano])) {
      const [modalidade, tipo] = chave.split('|');
      total += n;
      if ((!m || m === modalidade) && (!t || t === tipo)) parte += n;
    }
    return percentual ? 100 * parte / total : parte;
  });
}

const formatar = v => campo('medida').value === 'p'
  ? v.toLocaleString('pt-BR', { minimumFractionDigits: 1, maximumFractionDigits: 1 }) + '%'
  : v.toLocaleString('pt-BR');

function grafico(lugar, valores) {
  const percentual = campo('medida').value === 'p';
  const maximo = percentual ? 100 : Math.max(...valores) || 1;
  const barras = valores.map((v, i) => {
    const h = 150 * v / maximo, x = 8 + i * 58, rotulo = formatar(v);
    return `<rect x="${x}" y="${180 - h}" width="46" height="${h}" rx="3" fill="#2a78d6"><title>${ANOS[i]}: ${rotulo}</title></rect>
      <text x="${x + 23}" y="${174 - h}" text-anchor="middle">${rotulo}</text>
      <text x="${x + 23}" y="197" text-anchor="middle" fill="#52514e">${ANOS[i]}</text>`;
  }).join('');
  return `<figure><figcaption>${lugar}</figcaption><svg viewBox="0 0 294 204" role="img" aria-label="${lugar}: ${valores.map((v, i) => ANOS[i] + ' ' + formatar(v)).join(', ')}">${barras}</svg></figure>`;
}

function desenhar() {
  const percentual = campo('medida').value === 'p';
  const series = Object.keys(DADOS).map(l => [l, serie(l)]);
  const filtros = [campo('modalidade').value, campo('tipo').value.toLowerCase()].filter(Boolean).join(', ');
  campo('titulo').textContent = (percentual ? 'Participação no total' : 'Bolsas concedidas') + (filtros ? ': ' + filtros : '');
  campo('graficos').innerHTML = series.map(([l, v]) => grafico(l, v)).join('');
  campo('escala').textContent = percentual
    ? 'Os três gráficos usam a mesma escala, de 0 a 100%.'
    : 'Cada gráfico tem sua própria escala: compare a tendência, não a altura das barras entre lugares.';
  campo('tabela').innerHTML = '<tr><th>Lugar</th>' + ANOS.map(a => `<th>${a}</th>`).join('') + '</tr>' +
    series.map(([l, v]) => `<tr><td>${l}</td>${v.map(x => `<td>${formatar(x)}</td>`).join('')}</tr>`).join('');
}

document.querySelector('form').addEventListener('change', desenhar);
desenhar();
</script>
</html>
"""


def main():
    with ENTRADA.open(encoding="utf-8", newline="") as f:
        linhas = list(csv.DictReader(f))
    dados = {}
    for lugar, filtro in LUGARES.items():
        anos = collections.defaultdict(collections.Counter)
        for r in filter(filtro, linhas):
            anos[r["ano"]][f'{r["modalidade"]}|{r["tipo_bolsa"]}'] += int(r["bolsas"])
        dados[lugar] = anos
    assert sum(sum(c.values()) for c in dados["Brasil"].values()) == sum(int(r["bolsas"]) for r in linhas)
    SAIDA.write_text(PAGINA.replace("__DADOS__", json.dumps(dados, ensure_ascii=False)), encoding="utf-8")
    print(SAIDA.name, SAIDA.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
