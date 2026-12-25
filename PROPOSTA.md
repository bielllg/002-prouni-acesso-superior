# ProUni — Acesso ao ensino superior

**Tópico:** Análise de Dados · **Categoria:** Grandes projetos

> **Para fazer este projeto, abra [COMO-TRABALHAR.md](COMO-TRABALHAR.md).**

Dificuldade: 2/5

**Nível de documentação: COMPLETO — 2 fluxogramas (geral e técnico).**

**Por que este projeto se encaixa nesse nível:** A análise histórica por vários recortes justifica documentação de integração e comunicação pública.

**O que documentar e entregar:** Relatório ou site com séries e filtros; reconciliar totais e distinguir oferta de concessão. Documentar denominadores e licenças.

## Fluxograma(s)

### Geral

```mermaid
flowchart TD
    P0["Bolsas"]
    P1["Distribuição"]
    P2["Desigualdades"]
    P3["Síntese"]
    P0 --> P1
    P1 --> P2
    P2 --> P3
```

### Técnico

```mermaid
flowchart TD
    P0["Bases por ano"]
    P1["Padronização"]
    P2["Junções"]
    P3["Agregações"]
    P4["Conferência"]
    P0 --> P1
    P1 --> P2
    P2 --> P3
    P3 --> P4
```

**Tipo de início: Investigação aberta** — Explorar como as bolsas são distribuídas, sem obrigar uma hipótese causal.

O estudo poderia reconstruir a evolução do ProUni por município, curso, modalidade e tipo de bolsa, observando mudanças que merecem aprofundamento. O resultado seria uma investigação sobre oportunidades educacionais, e não uma calculadora de aprovação sem dados de concorrência.

## Como desenvolver a investigação

Padronizar cursos e períodos; calcular participações e variações; comparar municípios com denominadores compatíveis; investigar mudanças atípicas e explicar os limites dos dados.

## Escopo, dados e resultados esperados

Investigar a distribuição das bolsas e a evolução do acesso ao ensino superior no Brasil.

**Abordagem inicial:** Exploratória e descritiva, seguida de análise diagnóstica.

**Dados que você poderia coletar:**

- Bolsas concedidas por ano, município e estado.
- Cursos, instituições e modalidades de ensino.
- Bolsas integrais e parciais.
- Perfil agregado dos beneficiários, conforme os campos disponíveis.
- População e indicadores socioeconômicos regionais.

![Imagem de referência, com dados fictícios](imagens/imagem-referencia.svg)

**Linhas de investigação:**

- Evolução histórica e distribuição territorial das bolsas.
- Diferenças entre cursos, modalidades e perfis de beneficiários.
- Relação entre bolsas concedidas e indicadores socioeconômicos; analisar oferta somente se houver uma base específica.

Você poderia utilizar estatística descritiva, séries temporais, análise de proporções e cruzamento de bases.

**Site interativo:** Atlas interativo do ProUni com gráficos, mapas e filtros. Não estimar chances de aprovação sem dados de candidatos e concorrência.

**Possíveis fontes de dados:** [Portal de Dados Abertos, ProUni 2005–2020](https://dados.gov.br/dados/conjuntos-dados/mec-prouni) para bolsas concedidas e [IBGE/SIDRA](https://www.ibge.gov.br/sidra) para indicadores populacionais. Bolsas ofertadas e inscrições exigem bases próprias.

**Recorte inicial:** Cinco anos completos de bolsas concedidas (entre 2005 e 2020), comparando Brasil, Minas Gerais e Belo Horizonte por curso, modalidade e tipo de bolsa.

**Indicadores principais:** Total de bolsas concedidas, variação anual, participação de bolsas integrais, participação do EAD e bolsas por mil habitantes na faixa etária escolhida, quando o denominador for compatível.

**Cuidados:** Distinguir bolsas ofertadas, concedidas e candidatos inscritos. Comparar períodos equivalentes e documentar mudanças na base; bolsas concedidas não medem sozinhas o impacto do programa.

## Como aplicar na prática

Construa uma tabela ano–município–modalidade–tipo de bolsa e confira se a unidade da base é oferta ou concessão. Compare participação de bolsas integrais e parciais e variação anual; não calcule probabilidade de aprovação sem o número de candidatos elegíveis. O produto final deve mostrar as fontes e o período no gráfico.

## Cuidado técnico

A base de bolsas concedidas não representa todas as bolsas ofertadas nem todos os candidatos.

> **Atenção com as fontes:** nem toda fonte é oficial ou 100% confiável. Os dados podem ter erros, mudar, sair do ar ou variar de uma fonte para outra. Confira quem publica, a data e a licença, compare com outra fonte quando der e registre qual você usou. "(não oficial)" marca o que não vem de órgão público ou operador oficial.
