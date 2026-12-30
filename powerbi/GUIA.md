# Versão Power BI

Situação: **projeto gerado, ainda não aberto no Power BI Desktop**. Os arquivos passam nos esquemas JSON da Microsoft, mas isso não garante que as páginas e as medidas funcionem. O `.pbix` e o print ainda não existem.

**Decisão que o relatório apoia:** entender como modalidade e tipo de bolsa mudaram no lugar escolhido, para o público geral.

## Abrir

1. Instale o Power BI Desktop (gratuito, pela Microsoft Store).
2. Abra `powerbi/ProUni.pbip`. Se o programa recusar o formato, ative os recursos de projeto do Power BI em **Arquivo > Opções > Recursos de visualização**.
3. **Página inicial > Transformar dados > Editar parâmetros**: em `PastaDados`, cole o caminho completo da pasta `dados\tratado` deste projeto.
4. Clique em **Atualizar** e confira a tabela abaixo.

## Páginas

| Página | Pergunta que responde | Conteúdo |
| --- | --- | --- |
| Descobertas | O que mudou? | Quatro textos com o número principal de cada descoberta |
| Visão geral | Como mudou no meu lugar? | Filtros de lugar e ano, 4 cartões, colunas por modalidade e por tipo, matriz, linhas de EAD |
| Estados e cidades | Onde? | Bolsas e parte em EAD por estado, tabela de cidades |

Na Visão geral, os gráficos com todos os anos ignoram o filtro de ano. Os textos da página Descobertas são fixos (Brasil, 2016 contra 2020).

## Conferir (ano 2020)

| Lugar | Bolsas | % EAD | % Integral | Variação desde 2016 |
| --- | --- | --- | --- | --- |
| Brasil (nada marcado) | 166.830 | 32,3% | 78,4% | −30,3% |
| Minas Gerais (`MG`) | 18.938 | 28,2% | 73,0% | −24,8% |
| Belo Horizonte (`MG` > `Belo Horizonte`) | 3.064 | 20,4% | 68,9% | −46,6% |

Se algum número divergir, pare e revise os filtros antes de continuar.

## Antes de dar por pronto

- [ ] Os três lugares batem com a tabela acima.
- [ ] Nenhum visual mostra erro ou texto cortado.
- [ ] A navegação por teclado segue a ordem de leitura.
- [ ] Sem **Publicar na Web**, que deixa o relatório público.
- [ ] Salvar como `powerbi/prouni.pbix` e guardar um print em `imagens/`.

## Alterar

`src/powerbi.py` gera o projeto a partir de [`medidas.dax`](medidas.dax), [`tema.json`](tema.json) e dos dados tratados. Rodar de novo **apaga** ajustes feitos à mão no Power BI dentro de `ProUni.Report` e `ProUni.SemanticModel`.
