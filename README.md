# ProUni: menos bolsas, mais ensino a distância

Em 2016, o ProUni concedeu 239 mil bolsas. Em 2020, foram 167 mil, **30,3% a menos**. No mesmo período, a fatia do EAD foi de 20% para 32% do total.

Este projeto mostra onde essa mudança aconteceu, usando 1,1 milhão de bolsas dos dados abertos do MEC.

**[Abrir o dashboard](https://prouni-dashboard.vercel.app)** · **[Baixar o Power BI (.pbix)](powerbi/ProUni.pbix)**

[![Tela de descobertas do dashboard](imagens/descobertas.png)](https://prouni-dashboard.vercel.app)

## O que os dados mostram

1. **A queda foi no presencial.** As bolsas presenciais caíram 41,0%, de 191 mil para 113 mil. As de EAD cresceram 12,5%.
2. **Mais bolsas integrais? Só na proporção.** Elas passaram de 65,8% para 78,4% do total, mas em número caíram 16,9%. A fatia cresceu porque as parciais caíram muito mais: 55,9%.
3. **Belo Horizonte perdeu quase metade das bolsas.** A queda foi de 46,6%, contra 24,8% em Minas Gerais e 30,3% no Brasil.
4. **O tombo foi em 2020.** Só naquele ano o total caiu 26,0%. Até 2019, a queda acumulada era de 5,7%.

| Lugar | Bolsas 2016 → 2020 | Parte em EAD | Parte integral |
| --- | --- | --- | --- |
| Brasil | 239.262 → 166.830 | 20,0% → 32,3% | 65,8% → 78,4% |
| Minas Gerais | 25.198 → 18.938 | 17,4% → 28,2% | 58,1% → 73,0% |
| Belo Horizonte | 5.738 → 3.064 | 10,5% → 20,4% | 47,4% → 68,9% |

Os dados mostram **o que** mudou, não **por quê**. A pandemia começou em 2020, mas este estudo não testou se ela explica a queda.

![Participação do EAD por ano](imagens/participacao-ead.png)

## Como foi feito

### Fluxograma geral

Da pergunta à resposta:

```mermaid
flowchart TD
    A["Pergunta<br/>O que mudou nas bolsas do ProUni?"] --> B["Dados<br/>1,1 milhão de bolsas, 2016 a 2020"]
    B --> C["Comparação<br/>EAD e presencial, integral e parcial"]
    C --> D["Lugares<br/>Brasil, Minas Gerais e Belo Horizonte"]
    D --> E["Resposta<br/>30,3% menos bolsas e mais EAD"]
    E --> F["Site e Power BI"]
    classDef destaque fill:#2746d8,stroke:#2746d8,color:#ffffff
    class E destaque
```

### Fluxograma técnico

Dos arquivos do MEC à publicação:

```mermaid
flowchart TD
    A["dados/bruto<br/>5 arquivos do MEC"] --> B["tratar.py<br/>padroniza rótulos e cidades, tira dados pessoais"]
    B --> C["bolsas.csv<br/>contagem por ano, cidade, modalidade e tipo"]
    C --> D["analise.py<br/>indicadores e descobertas"]
    D --> E["relatorio.py<br/>site"]
    D --> F["powerbi.py<br/>projeto do Power BI"]
    E --> G{"Números iguais?"}
    F --> G
    A -.->|"recontagem separada"| G
    G -->|"sim"| H["Publicação"]
    G -->|"não"| B
    classDef destaque fill:#2746d8,stroke:#2746d8,color:#ffffff
    class G destaque
```

As porcentagens são sempre sobre o total de bolsas do mesmo lugar e ano.

O que deu trabalho na limpeza:

- **Cada ano veio de um jeito.** Mudam os nomes das colunas, a codificação e os rótulos: "EDUCAÇÃO A DISTÂNCIA" em um ano, "EAD" em outro.
- **2020 tem duas colunas de município.** Usar a errada dava 5.631 bolsas em Belo Horizonte. O certo, pela residência do bolsista, é 3.064.
- **Cidades com dois nomes.** Embu das Artes, por exemplo, virava "Embu" em outros anos e a série se partia em duas.

Todas as regras estão no [dicionário dos dados](dados/tratado/DICIONARIO.md), e as decisões e os erros, no [diário do projeto](DIARIO.md).

## Dá para confiar nos números?

**Nas contas, sim.** Os arquivos originais foram recontados por um caminho separado, e o resultado foi igual ao do site e ao do Power BI em todos os estados e anos.

**Na fonte, em parte.** A [ABMES](https://abmes.org.br/arquivos/pesquisas/ABMESPesquisa_PROUNI2019.pdf), associação do setor, publicou até 2018 os totais do Sisprouni, o sistema do MEC:

| Ano | Aqui | Sisprouni, via ABMES | Diferença | EAD aqui | EAD na ABMES |
| --- | --- | --- | --- | --- | --- |
| 2016 | 239.262 | 239.262 | 0 | 20,0% | 20% |
| 2017 | 236.636 | 240.883 | −1,8% | 22,1% | 25% |
| 2018 | 241.032 | 244.117 | −1,3% | 23,8% | 28% |
| 2019 | 225.555 | não encontrado | | 29,8% | |
| 2020 | 166.830 | não encontrado | | 32,3% | |

O motivo da diferença em 2017 e 2018 não foi descoberto. Para 2020, que sustenta as descobertas, não foi encontrada fonte independente. Uma [dissertação da Unioeste](https://tede.unioeste.br/bitstream/tede/8204/2/Juliana%20P.%20Vasconcelos.pdf) chegou aos mesmos cinco totais, mas a partir destes mesmos arquivos: ela confirma a conta, não a fonte.

## O que estes dados não dizem

- **Chance de conseguir bolsa.** São bolsas concedidas. Não há vagas ofertadas nem candidatos.
- **Onde a pessoa estuda.** Estado e cidade são os de residência do bolsista.
- **Se toda bolsa parcial de 2020 é de 50%.** O arquivo daquele ano diz só `PARCIAL`. Aqui ele conta como 50%, igual aos outros anos, mas a [lei](https://www.unisinos.br/graduacao/images/docs/2024/prouni/Lei_11096_2005.pdf) também previa 25%.
- **Se faltam registros em 2019.** O arquivo termina com 15.477 linhas vazias, que foram descartadas.

Há um [pedido ao MEC](PEDIDO-LAI.md) escrito sobre essas dúvidas, ainda não enviado.

## Site e Power BI

O **site** é um arquivo só, [`relatorio.html`](relatorio.html), e funciona sem internet. Dá para escolher estado e ano, ver o mapa e o ranking de cidades e baixar a série em CSV.

![Visão geral do dashboard, Brasil em 2020](imagens/dashboard.png)

O **Power BI** tem os mesmos números e deixa filtrar por qualquer cidade. O [guia](powerbi/GUIA.md) mostra como abrir e o que foi testado.

![Descobertas no Power BI](imagens/powerbi-descobertas.png)

## Rodar no seu computador

Com Python 3 instalado, os dados tratados já bastam para refazer a análise e o site:

```bash
pip install -r requirements.txt
python src/analise.py
python src/relatorio.py
```

Para refazer desde o começo, baixe pelo navegador os cinco arquivos de 2016 a 2020 na [página do MEC](https://dados.gov.br/dados/conjuntos-dados/mec-prouni), coloque em `dados/bruto/` sem renomear e rode antes `python src/tratar.py`. Para gerar de novo o projeto do Power BI, rode `python src/powerbi.py`.

| Pasta | O que tem |
| --- | --- |
| `dados/tratado/` | Contagens por ano, cidade, modalidade e tipo, com o dicionário |
| `src/` | Limpeza, análise e geração do site e do Power BI |
| `powerbi/` | `.pbix` pronto, projeto editável e guia |
| `imagens/` | Gráficos e telas |

## Próximos passos

- Calcular bolsas por habitante, com a população do IBGE.
- Separar por curso.
- Enviar o pedido ao MEC e atualizar as limitações com a resposta.

## Créditos

- **Dados:** MEC, [Bolsas concedidas e perfil dos beneficiários do ProUni](https://dados.gov.br/dados/conjuntos-dados/mec-prouni), baixados em 25/12/2026. Licença ODbL, que vale também para as tabelas de `dados/tratado/`. Os arquivos originais têm dados pessoais e não estão aqui.
- **Uso de IA:** escolhi o tema, o recorte e as referências visuais e revisei as versões. O assistente Claude, da Anthropic, escreveu o código e os textos e fez as conferências.
- **Logo:** identifica o programa estudado. Este é um estudo independente, sem vínculo com o MEC.
