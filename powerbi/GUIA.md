# Como abrir e usar o Power BI

O mesmo estudo do site, com filtro para qualquer cidade do país. Conferido no Power BI Desktop 2.161 em 01/01/2027.

![Visão geral no Power BI](../imagens/powerbi-visao-geral.png)

## Abrir

Para ver o relatório, instale o Power BI Desktop (gratuito, pela Microsoft Store) e abra [`ProUni.pbix`](ProUni.pbix). Os dados já estão dentro.

Para editar o projeto gerado pelo código:

1. Abra `powerbi/ProUni.pbip`. Se o programa recusar o formato, ative os recursos de projeto do Power BI em **Arquivo > Opções > Recursos de visualização**.
2. **Página inicial > Transformar dados > Editar parâmetros**: em `PastaDados`, cole o caminho completo da pasta `dados\tratado` deste projeto.
3. Clique em **Atualizar agora** e, se aparecer o aviso de alterações pendentes, em **Aplicar alterações**.

## Páginas

| Página | Pergunta que responde | Conteúdo |
| --- | --- | --- |
| Descobertas | O que mudou? | Quatro descobertas, cada uma com o número principal e um gráfico |
| Visão geral | Como mudou no meu lugar? | Filtros de lugar e ano, 4 cartões, colunas por modalidade e por tipo, matriz, linhas da parte em EAD e da parte integral no Brasil, em MG e em BH |
| Estados e cidades | Onde? | Bolsas e parte em EAD por estado, tabela de cidades |

O filtro de lugar tem busca: digite a cidade, abra o estado e marque. O ano escolhido vale também na página Estados e cidades; o lugar, não.

Em Estados e cidades, clicar na barra de um estado mostra só as cidades dele; clicar de novo desfaz. As tabelas são só leitura: clicar numa linha não muda os outros visuais, e clicar no cabeçalho ordena.

Na Visão geral, os gráficos com todos os anos ignoram o filtro de ano. A página Descobertas é fixa (2016 contra 2020, sem filtros): os textos vêm de `src/analise.py` e os gráficos, do modelo. Clicar num gráfico não muda os outros.

## Conferir (ano 2020)

| Lugar | Bolsas | % EAD | % Integral | Variação desde 2016 |
| --- | --- | --- | --- | --- |
| Brasil (nada marcado) | 166.830 | 32,3% | 78,4% | −30,3% |
| Minas Gerais (`MG`) | 18.938 | 28,2% | 73,0% | −24,8% |
| Belo Horizonte (`MG` > `Belo Horizonte`) | 3.064 | 20,4% | 68,9% | −46,6% |

Em 30/12/2026, 12 medidas foram consultadas no modelo aberto, por estado e ano, e comparadas com uma recontagem dos arquivos originais: 1.740 valores, nenhuma diferença. Em 01/01/2027, a consulta foi repetida contra o HTML, sem diferença, e as 3 medidas de variação por lugar bateram com os dados tratados nos cinco anos.

Se algum número sair diferente, veja se ficou um filtro marcado.

## O que foi testado

- Os três lugares batem com a tabela acima.
- Nenhum visual mostra erro ou texto cortado, e os 27 estados aparecem sem rolagem.
- Filtros com o mouse: busca por Belo Horizonte, ano 2018 e troca de página, com os números iguais aos do site.
- Teclado: na Visão geral, a tecla Tab segue a ordem de leitura. As outras páginas usam a mesma regra, mas não foram testadas.

## Alterar

`src/powerbi.py` gera o projeto a partir de [`medidas.dax`](medidas.dax), [`tema.json`](tema.json) e dos dados tratados. Rodar de novo **apaga** ajustes feitos à mão no Power BI dentro de `ProUni.Report` e `ProUni.SemanticModel`. O `.pbix` não muda sozinho: salve de novo em **Arquivo > Salvar como**.
