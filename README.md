# ProUni: modalidade e tipo de bolsa (2016–2020)

## Pergunta

Como a participação do EAD e das bolsas integrais e parciais concedidas pelo ProUni mudou no Brasil, em Minas Gerais e em Belo Horizonte entre 2016 e 2020?

## Descobertas principais

1. **Menos bolsas:** o total caiu 30,3% entre 2016 e 2020, e a maior parte da queda veio em 2020.
2. **A queda foi no presencial:** as bolsas presenciais caíram 41,0% enquanto as de EAD cresceram 12,5%.
3. **A fatia integral subiu, o número não:** as parciais caíram 55,9% e as integrais, 16,9%.
4. **Belo Horizonte perdeu mais que o país:** −46,6%, contra −24,8% em Minas Gerais e −30,3% no Brasil.

![Tela de descobertas do dashboard](imagens/descobertas.png)

## Resultados

Entre 2016 e 2020, nos três recortes, o total de bolsas caiu e a participação do EAD e das bolsas integrais subiu.

| Lugar | Bolsas 2016 → 2020 | EAD 2016 → 2020 | Integrais 2016 → 2020 |
| --- | --- | --- | --- |
| Brasil | 239.262 → 166.830 | 20,0% → 32,3% | 65,8% → 78,4% |
| Minas Gerais | 25.198 → 18.938 | 17,4% → 28,2% | 58,1% → 73,0% |
| Belo Horizonte | 5.738 → 3.064 | 10,5% → 20,4% | 47,4% → 68,9% |

![Participação do EAD por ano](imagens/participacao-ead.png)

![Participação das bolsas integrais por ano](imagens/participacao-integral.png)

![Bolsas concedidas por ano](imagens/bolsas-por-ano.png)

Participação não é quantidade. No Brasil, as bolsas EAD foram de 47.865 para 53.825, enquanto as presenciais caíram de 191.397 para 113.005. As integrais também caíram em número (157.406 → 130.744); a participação delas subiu porque as parciais caíram mais (81.856 → 36.086).

A série completa está em [`dados/tratado/indicadores.csv`](dados/tratado/indicadores.csv). O estudo é descritivo e não explica as causas dessas mudanças.

## Relatório com filtros

**Veja no ar: https://prouni-dashboard.vercel.app**

É o arquivo [`relatorio.html`](relatorio.html), que também abre no navegador sem internet, com quatro telas no menu lateral:

- **Descobertas:** as quatro mudanças principais, cada uma com um atalho para o painel.
- **Visão geral:** indicadores com tendência, bolsas por ano, composição, comparação entre Brasil, MG e BH e maiores estados.
- **Estados e cidades:** mapa em blocos, mapa de calor por estado e ano e ranking de cidades.
- **Dados:** série completa do lugar escolhido, com exportação em CSV.

Há filtros por lugar e ano e tema claro ou escuro; a página abre no tema do aparelho.

![Visão geral do dashboard, Brasil em 2020](imagens/dashboard.png)

## Versão Power BI

[`powerbi/ProUni.pbix`](powerbi/ProUni.pbix) abre direto no Power BI Desktop, já com os dados. Tem três páginas, filtros por estado, cidade e ano e medidas DAX. As medidas batem com os números do HTML em todos os estados e anos, e os filtros foram testados com o mouse. O projeto editável é o `powerbi/ProUni.pbip`, gerado por `src/powerbi.py`; veja o [guia](powerbi/GUIA.md).

![Descobertas no Power BI](imagens/powerbi-descobertas.png)

![Visão geral no Power BI](imagens/powerbi-visao-geral.png)

## De onde vieram os dados

- MEC, [Bolsas concedidas e perfil dos beneficiários do ProUni](https://dados.gov.br/dados/conjuntos-dados/mec-prouni), arquivos de 2016 a 2020.
- Licença ODbL. Baixados em 25/12/2026.

Os arquivos originais têm dados pessoais e **não** estão neste repositório.

## Como rodar

1. Baixe os cinco arquivos (CSV ou ZIP+CSV) pela página acima e coloque em `dados/bruto/`, sem renomear. O portal recusou o download automatizado, então o download é feito pelo navegador.
2. Com Python 3 instalado:

```bash
pip install -r requirements.txt
python src/tratar.py
python src/analise.py
python src/relatorio.py
python src/powerbi.py
```

O site não se atualiza sozinho. Depois de gerar de novo, copie `relatorio.html` como `index.html` para uma pasta vazia chamada `prouni-dashboard` e rode nela `npx vercel deploy --prod`.

Sem os arquivos originais, `python src/analise.py` roda sozinho a partir de `dados/tratado/bolsas.csv`.

## O que foi feito

```mermaid
flowchart TD
    A["Bolsas concedidas"] --> B["Modalidade e tipo"] --> C["Brasil, MG e BH"] --> D["Síntese"]
```

```mermaid
flowchart TD
    A["5 arquivos anuais"] --> B["Padronização de rótulos e codificação"]
    B --> C["Tabela agregada sem dados pessoais"]
    C --> D["Indicadores por ano e lugar"]
    D --> E["Conferência dos totais e gráficos"]
```

As regras de tratamento estão em [`dados/tratado/DICIONARIO.md`](dados/tratado/DICIONARIO.md).

## Validação

**Contra os próprios arquivos:** o total tratado de cada ano é igual ao número de linhas preenchidas do original, e EAD + presencial e integral + parcial somam o total em todos os recortes. Uma recontagem separada, direto dos arquivos originais, deu os mesmos números do HTML e do Power BI em todos os estados e anos.

**Contra outra fonte:** a [ABMES](https://abmes.org.br/arquivos/pesquisas/ABMESPesquisa_PROUNI2019.pdf) (associação do setor) publicou totais do Sisprouni, o sistema do MEC, até 2018.

| Ano | Este projeto | Sisprouni, via ABMES | Diferença | EAD aqui | EAD na ABMES |
| --- | --- | --- | --- | --- | --- |
| 2016 | 239.262 | 239.262 | 0 | 20,0% | 20% |
| 2017 | 236.636 | 240.883 | −4.247 (−1,8%) | 22,1% | 25% |
| 2018 | 241.032 | 244.117 | −3.085 (−1,3%) | 23,8% | 28% |
| 2019 | 225.555 | não encontrado | | 29,8% | |
| 2020 | 166.830 | não encontrado | | 32,3% | |

- A diferença de 2017 e 2018 não foi explicada. As descobertas comparam 2016 com 2020 e não dependem desses dois anos.
- Uma [dissertação da Unioeste](https://tede.unioeste.br/bitstream/tede/8204/2/Juliana%20P.%20Vasconcelos.pdf) chegou aos mesmos cinco totais e percentuais. Ela usa os mesmos dados abertos do MEC: confirma o processamento, não a fonte.
- O [MEC informou ao Senado](https://legis.senado.leg.br/sdleg-getter/documento/download/0eebc373-4bae-4fe3-8422-c1279c1ffe8f) 2.978.686 bolsas ocupadas de 2005 a 2021. O número é compatível com os totais daqui, mas não permite conferir cada ano.

## Limitações

- São bolsas **concedidas**, não ofertadas nem candidatos inscritos. Não dá para estimar chance de aprovação.
- MG e BH são o local de **residência** do beneficiário, não da instituição.
- O arquivo de 2020 informa apenas `PARCIAL`; foi assumido que equivale a `PARCIAL 50%`. É provável, mas não confirmado: a [lei da época](https://www.unisinos.br/graduacao/images/docs/2024/prouni/Lei_11096_2005.pdf) também permitia bolsas de 25%, e a [notícia da oferta de 2020](https://agenciabrasil.ebc.com.br/educacao/noticia/2020-07/inscricoes-para-o-prouni-comecam-hoje-com-quase-170-mil-bolsas) fala só em integrais e em metade do valor.
- O CSV de 2019 tem 15.477 linhas vazias, descartadas. Não foi possível saber se faltam registros.
- Os totais de 2019 e 2020 não têm confirmação independente, e os de 2017 e 2018 ficam abaixo dos do Sisprouni.
- A queda de 2020 não foi investigada.
- O dicionário oficial do MEC não foi lido: o site bloqueou o acesso automático. Ele é de dezembro de 2016, anterior ao rótulo `PARCIAL` de 2020.

## Próximos passos (pendente)

- Enviar o [pedido ao MEC](PEDIDO-LAI.md) sobre os totais de 2016 a 2020 e o significado de `PARCIAL`. O texto está pronto.
- Análise por curso, por habitante (IBGE) e por perfil dos beneficiários.

## Logo

O logo do Prouni identifica o programa estudado. Este é um estudo independente, sem vínculo com o MEC.

## Uso de IA

A proposta foi elaborada com apoio de IA. Na execução, o assistente Claude escreveu os scripts, a documentação e os gráficos, com o escopo escolhido pelo autor. As conferências descritas em "Validação" estão nos próprios scripts. Durante o trabalho, uma contagem errada de Belo Horizonte em 2020 (coluna de município trocada) foi identificada e corrigida.

A proposta original está em [PROPOSTA.md](PROPOSTA.md) e o diário de decisões em [COMO-TRABALHAR.md](COMO-TRABALHAR.md).
