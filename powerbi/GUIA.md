# Versão Power BI: roteiro de montagem

Situação: **pendente**. O arquivo `.pbix` ainda não foi montado.

**Decisão que a página apoia:** entender como modalidade e tipo de bolsa mudaram no lugar escolhido, para o público geral.

## 1. Preparar

1. Instale o Power BI Desktop (gratuito, pela Microsoft Store).
2. **Obter dados > Texto/CSV** > `dados/tratado/bolsas.csv`. Origem do arquivo: UTF-8.
3. Em **Transformar dados**, confira os tipos: `ano` e `bolsas` como número inteiro; o resto como texto. Nome da tabela: `bolsas`.
4. **Exibição > Temas > Procurar temas** > `powerbi/tema.json`.
5. Crie as medidas de [`medidas.dax`](medidas.dax). Formate as `%` como percentual com 1 casa.

## 2. Montar a página (16:9)

```
| Título                        [Lugar: uf > municipio] [Ano]      |
| [Bolsas]            [% EAD]              [% Integral]           |
| [Colunas: modalidade por ano]   [Colunas: tipo por ano]          |
| [Linhas: EAD nos três lugares]  [Matriz: modalidade x tipo]      |
| Fonte e ressalvas                                                |
```

| Visual | Campos | Ajuste |
| --- | --- | --- |
| Segmentação Lugar | `uf`, `municipio` (hierarquia) | nada marcado = Brasil; MG; MG > BELO HORIZONTE |
| Segmentação Ano | `ano` | seleção única, começa em 2020 |
| 3 cartões | `Bolsas`, `% EAD`, `% Integral` | linha de apoio com a medida de mudança desde 2016 |
| Colunas empilhadas | eixo `ano`, valor `Bolsas`, legenda `modalidade` | em **Editar interações**, a segmentação Ano não filtra |
| Colunas empilhadas | eixo `ano`, valor `Bolsas`, legenda `tipo_bolsa` | idem |
| Linhas | eixo `ano`, as três medidas `% EAD <lugar>` | a segmentação Ano não filtra |
| Matriz | linhas `modalidade`, colunas `tipo_bolsa`, valor `Bolsas` | mostrar também como % do total geral |

Cores: Presencial `#2a78d6`, EAD `#eb6834`, Integral `#4a3aa7`, Parcial `#1baf7a`.

Rodapé: "Fonte: MEC, ProUni, bolsas concedidas 2016–2020. MG e BH indicam a residência do beneficiário. Estudo descritivo."

## 3. Conferir (ano 2020)

| Lugar | Bolsas | % EAD | % Integral | Variação desde 2016 |
| --- | --- | --- | --- | --- |
| Brasil | 166.830 | 32,3% | 78,4% | −30,3% |
| Minas Gerais | 18.938 | 28,2% | 73,0% | −24,8% |
| Belo Horizonte | 3.064 | 20,4% | 68,9% | −46,6% |

Se algum número divergir, pare e revise os filtros antes de continuar.

## 4. Antes de dar por pronto

- [ ] Os três lugares batem com a tabela acima.
- [ ] Todo visual tem título e texto alternativo.
- [ ] A navegação por teclado segue a ordem de leitura.
- [ ] Sem **Publicar na Web**, que deixa o relatório público.
- [ ] Salvar como `powerbi/prouni.pbix` e um print em `imagens/`.
