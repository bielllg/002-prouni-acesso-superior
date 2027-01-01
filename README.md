<div align="center">

<a href="https://prouni-dashboard.vercel.app"><img width="100%" src="imagens/banner.png" alt="Bolsas do ProUni por ano: 239 mil em 2016, 237 mil em 2017, 241 mil em 2018, 226 mil em 2019 e 167 mil em 2020, queda de 30,3%. A parte em EAD subiu de 20% para 32%."></a>

# ProUni: menos bolsas, mais ensino a distância

Como o EAD e as bolsas integrais mudaram no Brasil, em Minas Gerais e em Belo Horizonte,<br>em 1,1 milhão de bolsas dos dados abertos do MEC.

[![Período: 2016 a 2020](https://img.shields.io/badge/per%C3%ADodo-2016%20a%202020-2746d8)](#de-onde-vieram-os-dados) [![Bolsas: 1.109.315](https://img.shields.io/badge/bolsas-1.109.315-2746d8)](dados/tratado/DICIONARIO.md) [![Site](https://img.shields.io/website?url=https%3A%2F%2Fprouni-dashboard.vercel.app&label=site&up_message=no%20ar&down_message=fora%20do%20ar&up_color=2746d8)](https://prouni-dashboard.vercel.app) [![Dados: ODbL](https://img.shields.io/badge/dados-ODbL-c55a00)](https://opendatacommons.org/licenses/odbl/)

<a href="https://prouni-dashboard.vercel.app"><img height="44" src="imagens/botao-site.png" alt="Abrir o dashboard"></a> <a href="https://github.com/bielllg/002-prouni-acesso-superior/raw/main/powerbi/ProUni.pbix"><img height="44" src="imagens/botao-pbix.png" alt="Baixar o Power BI"></a>

[Resultados](#o-que-os-dados-mostram) | [Telas](#site-e-power-bi) | [Como foi feito](#como-foi-feito) | [Conferência](#dá-para-confiar-nos-números) | [Limitações](#o-que-estes-dados-não-dizem) | [Como rodar](#rodar-no-seu-computador)

</div>

## O que os dados mostram

| Bolsas concedidas | 2016 | 2020 | Variação |
| --- | ---: | ---: | ---: |
| **Brasil** | **239.262** | **166.830** | **-30,3%** |
| Presenciais | 191.397 | 113.005 | -41,0% |
| EAD | 47.865 | 53.825 | +12,5% |
| Integrais | 157.406 | 130.744 | -16,9% |
| Parciais | 81.856 | 36.086 | -55,9% |

O tombo foi em 2020. Só naquele ano o total caiu 26,0%. Até 2019, a queda acumulada era de 5,7%.

### O presencial caiu, o EAD não

As bolsas presenciais foram de 191 mil para 113 mil. Como as de EAD cresceram, elas chegaram a quase um terço do total em 2020.

![Participação do EAD por ano no Brasil, em Minas Gerais e em Belo Horizonte](imagens/participacao-ead.png)

### Mais bolsas integrais? Só na proporção

A fatia das integrais passou de 65,8% para 78,4%, mas o número delas também caiu. A fatia cresceu porque as parciais caíram muito mais.

<details>
<summary>Ver o gráfico das bolsas integrais</summary>

![Participação das bolsas integrais por ano no Brasil, em Minas Gerais e em Belo Horizonte](imagens/participacao-integral.png)

</details>

### Belo Horizonte perdeu quase metade das bolsas

| Lugar | 2016 | 2020 | Variação | Parte em EAD | Parte integral |
| --- | ---: | ---: | ---: | ---: | ---: |
| Brasil | 239.262 | 166.830 | -30,3% | 20,0% para 32,3% | 65,8% para 78,4% |
| Minas Gerais | 25.198 | 18.938 | -24,8% | 17,4% para 28,2% | 58,1% para 73,0% |
| **Belo Horizonte** | **5.738** | **3.064** | **-46,6%** | 10,5% para 20,4% | 47,4% para 68,9% |

As porcentagens são sempre sobre o total de bolsas do mesmo lugar e ano.

> [!NOTE]
> Os dados mostram o que mudou, não por quê. A pandemia começou em 2020, mas este estudo não testou se ela explica a queda.

## Site e Power BI

Os dois têm os mesmos números. O site abre em qualquer navegador, e o Power BI deixa filtrar por qualquer cidade.

| Site | Power BI |
| --- | --- |
| [![Descobertas no site](imagens/descobertas.png)](https://prouni-dashboard.vercel.app/#descobertas) | [![Descobertas no Power BI](imagens/powerbi-descobertas.png)](powerbi/GUIA.md) |
| [![Visão geral no site, Brasil em 2020](imagens/dashboard.png)](https://prouni-dashboard.vercel.app/#geral) | [![Visão geral no Power BI](imagens/powerbi-visao-geral.png)](powerbi/GUIA.md) |

No site dá para escolher estado e ano, ver o mapa e o ranking de cidades e baixar a série em CSV. Ele é um arquivo só, [`relatorio.html`](relatorio.html), e funciona sem internet. O [guia do Power BI](powerbi/GUIA.md) mostra como abrir o `.pbix` e o que foi testado.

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

### O que deu trabalho na limpeza

| No arquivo do MEC | O que causava | Como ficou |
| --- | --- | --- |
| Colunas, codificação e rótulos mudam a cada ano: "EDUCAÇÃO A DISTÂNCIA" em um, "EAD" em outro | Os anos não somavam juntos | Um nome só para cada coisa |
| 2020 tem duas colunas de município | Belo Horizonte aparecia com 5.631 bolsas | 3.064, pela residência do bolsista |
| 66 cidades com dois nomes, como "Embu" e "Embu das Artes" | A série se partia em duas | Um nome por cidade, sem mudar nenhum total |

Todas as regras estão no [dicionário dos dados](dados/tratado/DICIONARIO.md), e as decisões e os erros, no [diário do projeto](DIARIO.md).

## Dá para confiar nos números?

Nas contas, sim. Os arquivos originais foram recontados por um caminho separado, e o resultado foi igual ao do site e ao do Power BI em todos os estados e anos.

Na fonte, em parte. A [ABMES](https://abmes.org.br/arquivos/pesquisas/ABMESPesquisa_PROUNI2019.pdf), associação do setor, publicou até 2018 os totais do Sisprouni, o sistema do MEC:

| Ano | Aqui | Sisprouni, via ABMES | Diferença | EAD aqui | EAD na ABMES |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2016 | 239.262 | 239.262 | 0 | 20,0% | 20% |
| 2017 | 236.636 | 240.883 | -1,8% | 22,1% | 25% |
| 2018 | 241.032 | 244.117 | -1,3% | 23,8% | 28% |
| 2019 | 225.555 | não encontrado | | 29,8% | |
| 2020 | 166.830 | não encontrado | | 32,3% | |

O motivo da diferença em 2017 e 2018 não foi descoberto. Para 2020, que sustenta as descobertas, não foi encontrada fonte independente. Uma [dissertação da Unioeste](https://tede.unioeste.br/bitstream/tede/8204/2/Juliana%20P.%20Vasconcelos.pdf) chegou aos mesmos cinco totais, mas a partir destes mesmos arquivos: ela confirma a conta, não a fonte.

## O que estes dados não dizem

- A chance de conseguir bolsa. São bolsas concedidas, sem vagas ofertadas nem candidatos.
- Onde a pessoa estuda. Estado e cidade são os de residência do bolsista.
- Se toda bolsa parcial de 2020 é de 50%. O arquivo daquele ano diz só `PARCIAL`. Aqui ele conta como 50%, igual aos outros anos, mas a [lei](https://www.unisinos.br/graduacao/images/docs/2024/prouni/Lei_11096_2005.pdf) também previa 25%.
- Se faltam registros em 2019. O arquivo termina com 15.477 linhas vazias, que foram descartadas.

Há um [pedido ao MEC](PEDIDO-LAI.md) escrito sobre essas dúvidas, ainda não enviado.

## Rodar no seu computador

Com Python 3 instalado, os dados tratados já bastam para refazer a análise e o site:

```bash
pip install -r requirements.txt
python src/analise.py
python src/relatorio.py
```

<details>
<summary>Refazer desde os arquivos do MEC</summary>

1. Baixe pelo navegador os cinco arquivos de 2016 a 2020 na [página do MEC](https://dados.gov.br/dados/conjuntos-dados/mec-prouni).
2. Coloque em `dados/bruto/`, sem renomear.
3. Rode tudo em ordem:

```bash
python src/tratar.py
python src/analise.py
python src/relatorio.py
python src/powerbi.py
```

O último comando gera de novo o projeto editável do Power BI. O `.pbix` precisa ser salvo de novo pelo Power BI Desktop.

</details>

| Pasta | O que tem |
| --- | --- |
| [`dados/tratado/`](dados/tratado/) | Contagens por ano, cidade, modalidade e tipo, com o dicionário |
| [`src/`](src/) | Limpeza, análise e geração do site e do Power BI |
| [`powerbi/`](powerbi/) | `.pbix` pronto, projeto editável e guia |
| [`imagens/`](imagens/) | Gráficos e telas |

## Próximos passos

- Calcular bolsas por habitante, com a população do IBGE
- Separar por curso
- Enviar o pedido ao MEC e atualizar as limitações com a resposta

## De onde vieram os dados

Do MEC, no conjunto [Bolsas concedidas e perfil dos beneficiários do ProUni](https://dados.gov.br/dados/conjuntos-dados/mec-prouni), baixado em 25/12/2026. A licença é ODbL e vale também para as tabelas de `dados/tratado/`. Os arquivos originais têm dados pessoais e não estão aqui.

Sobre o uso de IA: escolhi o tema, o recorte e as referências visuais e revisei as versões. O assistente Claude, da Anthropic, escreveu o código e os textos e fez as conferências.

<div align="center">
<sub>Estudo independente, sem vínculo com o MEC. O logo do ProUni identifica o programa estudado.</sub><br>
<sub><a href="https://prouni-dashboard.vercel.app">Dashboard</a> | <a href="powerbi/GUIA.md">Guia do Power BI</a> | <a href="DIARIO.md">Diário</a> | <a href="https://github.com/bielllg">bielllg</a></sub>
</div>
