# Dicionário: `bolsas.csv`

Gerado por `python src/tratar.py` a partir dos arquivos do MEC (2016–2020). UTF-8, separado por vírgula.
Cada linha é uma combinação de ano, UF, município, modalidade e tipo, com a contagem de bolsas.

| Coluna | Descrição |
| --- | --- |
| `ano` | ano de concessão da bolsa |
| `uf` | UF do **beneficiário** (não da instituição) |
| `municipio` | município do beneficiário, em maiúsculas e sem acento |
| `modalidade` | `Presencial` ou `EAD` |
| `tipo_bolsa` | `Integral` ou `Parcial` |
| `bolsas` | quantidade de linhas do arquivo original nessa combinação |

## `municipios.csv`

Nome de exibição de cada município (`uf`, `municipio`, `nome`). Usa a grafia com acento quando algum ano a traz (principalmente 2016); os demais podem ficar sem acento. Variações de grafia do mesmo município não foram unificadas além de acento e maiúsculas.

## Regras de tratamento

- `EDUCAÇÃO A DISTÂNCIA` e `EAD` viram `EAD`.
- `BOLSA INTEGRAL` e `INTEGRAL` viram `Integral`.
- `BOLSA PARCIAL 50%` e `PARCIAL` viram `Parcial`. O arquivo de 2020 não informa o percentual; foi assumido que é a mesma categoria.
- 2019: 15.477 linhas totalmente vazias no fim do arquivo foram descartadas.
- 2020: usado `MUNICIPIO_BENEFICIARIO`. A coluna `MUNICIPIO` é outra e não foi usada.
- Linhas idênticas entre si foram mantidas: com CPF mascarado, não dá para afirmar que são repetição.
- CPF, data de nascimento, sexo, raça/cor, deficiência, instituição e curso não vão para a saída.

## Pendências

- O dicionário oficial (PDF do MEC) não foi baixado; o significado das colunas vem dos nomes e valores.
- Totais conferidos apenas contra os próprios arquivos, não contra outra fonte.
