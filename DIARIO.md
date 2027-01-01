# Diário do projeto

Decisões que mudaram o resultado e erros encontrados no caminho. O resumo está no [README](README.md).

## A pergunta

Como a participação do EAD e das bolsas integrais mudou no Brasil, em Minas Gerais e em Belo Horizonte entre 2016 e 2020?

Curso, população e perfil dos bolsistas ficaram de fora desta versão, para responder bem a uma pergunta só.

## Erros encontrados

| O que estava errado | Como apareceu | Correção |
| --- | --- | --- |
| BH em 2020 tinha 5.631 bolsas | O arquivo de 2020 tem duas colunas de município, e a usada não era a do bolsista | 3.064, pela coluna `MUNICIPIO_BENEFICIARIO` |
| 66 municípios apareciam com dois nomes | A série partia ao escolher Embu das Artes no Power BI | Grafias unificadas em `src/tratar.py`; nenhum total mudou |
| Filtro do Power BI cortado, sem busca por cidade, e Tab fora de ordem | Só ao usar o relatório com mouse e teclado | Filtro com busca e ordem de leitura corrigida |
| Números difíceis de ler no mapa de calor do site | Medição do contraste em todas as telas | Cores mais escuras e troca da cor da letra conforme o fundo |

## Decisões

| Data | Decisão | Motivo |
| --- | --- | --- |
| 25/12/2026 | Guardar só contagens, sem nenhuma linha por pessoa | Os arquivos do MEC têm dados pessoais, e a pergunta não precisa deles |
| 25/12/2026 | Tratar `PARCIAL` de 2020 como 50% | É o rótulo dos outros anos. A dúvida ficou registrada como limitação |
| 25/12/2026 | Fazer o site em um arquivo só, sem servidor | Qualquer pessoa abre, mesmo sem internet |
| 25/12/2026 | Incluir os 27 estados no mapa | A pergunta é sobre Brasil, MG e BH, mas quem é de outro estado também quer se achar |
| 30/12/2026 | Abrir com as descobertas, e não com o painel | O painel mostrava números, mas não dizia o que mudou |
| 30/12/2026 | Publicar a diferença para o Sisprouni em 2017 e 2018 | O leitor precisa saber até onde os números estão confirmados |
| 30/12/2026 | Tirar o filtro por clique nas tabelas do Power BI | Elas pareciam botões, e o clique atrapalhava a leitura |
| 01/01/2027 | Pintar só o cartão principal e deixar o resto em cinza | Com muitas cores, nenhuma descoberta se destacava |
| 01/01/2027 | Trocar os 27 estados do mapa de calor pelos 8 primeiros, com botão para ver todos | A lista inteira escondia quem importa |
