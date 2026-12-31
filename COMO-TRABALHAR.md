# Como trabalhar: ProUni — Acesso ao ensino superior

Nível de documentação: **completo**. Tudo o que você precisa para este projeto está nesta pasta: o [PROPOSTA.md](PROPOSTA.md) diz **o que é**; este arquivo diz **como fazer**.

## Passo a passo

1. **Entender o projeto.** Leia o PROPOSTA.md inteiro e preencha a ficha abaixo antes de abrir qualquer ferramenta.
2. **Conseguir os dados.** O PROPOSTA.md indica fontes possíveis. Abra cada uma e confirme licença, período e se existem os campos de que você precisa. Guarde o arquivo original em `dados/bruto` e não o edite.
3. **Preparar os dados.** Trate em uma cópia (`dados/tratado`), monte o dicionário de dados e anote cada regra: o que foi removido, preenchido ou convertido, e por quê.
4. **Fazer a primeira versão simples.** Siga a seção "Como aplicar na prática" do PROPOSTA.md. Comece pela versão mais simples que responde à pergunta e use-a como referência.
5. **Completar a solução.** Acrescente o restante do método. A cada decisão, anote no diário a alternativa considerada e o motivo da escolha.
6. **Validar.** Confira totais, casos conhecidos e casos de erro. Guarde as evidências dos testes.
7. **Documentar.** Ajuste os dois fluxogramas para o que você realmente fez. Escreva a camada humana (para quem decide) e a técnica (para quem reproduz).
8. **Publicar.** Siga a seção "Antes de publicar".

## Ficha antes de começar

- **Pergunta que quero responder:** Como a participação do EAD e das bolsas integrais e parciais concedidas pelo ProUni mudou no Brasil, em Minas Gerais e em Belo Horizonte entre 2016 e 2020?
- **Para quem é o resultado:** público geral (estudantes e recrutadores), com uma camada técnica separada.
- **Recorte (período, lugar, grupo):** 2016–2020; Brasil, MG e BH; bolsas concedidas, por modalidade e tipo. Curso, população e perfil ficam fora desta versão.
- **Uma linha dos dados representa:** aparentemente uma bolsa concedida, com o perfil do beneficiário (visto em 2016; falta confirmar no dicionário). UF e município são os do beneficiário, não os da instituição.
- **Fonte ou forma de geração dos dados (link):** MEC, "Bolsas concedidas e perfil dos beneficiários do Prouni": https://dados.gov.br/dados/conjuntos-dados/mec-prouni
- **Data de acesso, versão e licença** (se os dados são seus, escreva "gerados por mim" e a data): página consultada em 25/12/2026 (arquivos de 2016–2020 baixados em 25/12/2026; dicionário não baixado); última alteração em arquivo 03/10/2022; licença ODbL.
- **Como vou saber que deu certo:** os totais por ano batem entre o arquivo bruto e a base tratada; as participações somam 100%; o relatório responde à pergunta para os três lugares, com fonte e período em cada gráfico.

## Pastas sugeridas

Crie só as que for usar.

```
dados/bruto/       arquivo original, sem edição
dados/tratado/     resultado do tratamento
notebooks/         análise passo a passo
src/               código reutilizado ou aplicação (se houver)
imagens/           gráficos e telas do SEU resultado
```

## Regras que valem sempre

- Nem toda fonte é oficial ou 100% confiável e os dados podem variar. Confira quem publica, a data e a licença, compare quando der e registre qual usou.
- Nunca deixe faltar: objetivo, origem ou geração dos dados, método, resultado verificável, validação, limitações e transparência sobre o uso de IA.
- Não invente resultados e não publique dados privados.
- Os números de exemplo do PROPOSTA.md e a imagem de referência são fictícios. Eles não são o seu resultado.

## Checklist de documentação

- [x] Objetivo, público, escopo e critério de sucesso: completo
- [x] Fluxograma geral: sim (4–6 etapas)
- [x] Fluxograma técnico ou de método: sim
- [x] Origem, período, versão, licença e granularidade dos dados: documentação completa
- [x] Tratamento e dicionário de dados: detalhado, quando aplicável
- [ ] Metodologia e ferramentas: decisões e alternativas
- [ ] Documentação humana e técnica: duas camadas completas
- [x] Validação e limitações: testes e evidências completos
- [ ] Impacto e recomendações: conforme objetivo e público
- [x] Diário de erros e decisões: registrar durante o desenvolvimento
- [x] Uso de IA: registro de uso, decisões e validação
- [x] GitHub e execução: repositório organizado e instruções
- [x] Demonstração: relatório, aplicação, notebook ou simulação
- [ ] Site, vídeo ou GIF: quando melhorar a demonstração
- [ ] LinkedIn: recomendado
- [ ] Conclusão e próximos passos: completa

## Registro durante a execução

Preencha com o que realmente foi feito.

### Diário de decisões e erros

| Data | O que aconteceu ou foi decidido | Por quê |
| --- | --- | --- |
| 25/12/2026 | Arquivos 2016–2020 baixados. Há diferenças entre anos: 2016 e 2020 em Latin-1, os demais em UTF-8; rótulos de modalidade, tipo e sexo mudam; 2020 tem 17 colunas e outros nomes; o CSV de 2019 termina com 15.477 linhas vazias. | Precisam ser padronizados no tratamento. |
| 25/12/2026 | Tratamento em `src/tratar.py` gera `dados/tratado/bolsas.csv` (1.109.315 bolsas), sem dados pessoais. Regras em `dados/tratado/DICIONARIO.md`. | Responder à pergunta só com contagens agregadas. |
| 25/12/2026 | Corrigida uma contagem: BH em 2020 são 3.064 bolsas, não 5.631 (esse número usava a coluna `MUNICIPIO`, e não a do beneficiário). | 2020 tem duas colunas de município. |
| 25/12/2026 | Criado `relatorio.html` (gerado por `src/relatorio.py`), com filtros de modalidade, tipo e medida. Conferidos no navegador o total e a participação de EAD e de integrais. | Entregar o resultado ao público geral sem servidor nem biblioteca. |
| 25/12/2026 | Comparação dos totais com outra fonte: não encontrada nas buscas feitas; segue pendente. | Não afirmar uma validação que não houve. |
| 25/12/2026 | Relatório redesenhado como painel (`src/modelo.html`): filtros por lugar e ano no lugar de modalidade e tipo, que agora aparecem juntos nos gráficos e no cruzamento. Preparado o roteiro Power BI em `powerbi/`, ainda sem `.pbix`. | O visual anterior era genérico. |
| 25/12/2026 | Painel refeito como dashboard de tela única, com mapa de estados e ranking de cidades; `src/tratar.py` passou a gerar `municipios.csv`. | A versão anterior parecia um artigo, não um dashboard. O mapa amplia a exploração para todos os estados; a pergunta do projeto continua sendo Brasil, MG e BH. |
| 25/12/2026 | Dashboard refeito a partir de referências escolhidas pelo autor: tema claro e escuro, menu com três telas, cartões com variação, mapa de calor e exportação em CSV. | A versão escura estava apertada e repetia o mesmo percentual em vários gráficos. |
| 30/12/2026 | Incluída a tela de descobertas no HTML e gerado o projeto Power BI (`.pbip`), ainda sem abrir no Power BI Desktop. | O painel mostrava números, mas não dizia o que mudou. |
| 30/12/2026 | Projeto Power BI aberto no Power BI Desktop: os totais de 2020 de Brasil, MG e BH batem com o HTML. Corrigidos texto cortado, nomes de campos, eixos, cores das linhas e estados escondidos na rolagem. | Arquivos válidos nos esquemas ainda não mostravam como a tela ficava. |
| 30/12/2026 | Totais comparados com o Sisprouni divulgado pela ABMES: 2016 igual; 2017 e 2018 aqui são 1,8% e 1,3% menores, sem explicação. 2019 e 2020 seguem sem fonte independente. | Dizer até onde os números estão confirmados. |
| 30/12/2026 | Corrigido: 66 municípios apareciam com dois nomes (por exemplo, Embu das Artes em 2016 e Embu depois). Os totais não mudam. | Ao escolher uma dessas cidades no Power BI, a série ficava partida. |
| 30/12/2026 | No HTML: contraste do texto no mapa, nota sobre os dados visível também no celular e título de BH mais preciso. | Problemas vistos na revisão das telas. |
| 30/12/2026 | Power BI testado com mouse e teclado e salvo como `ProUni.pbix`. Corrigidos no teste: lista do filtro cortada, falta de busca por cidade e ordem do teclado invertida. | Esses problemas só apareceram ao usar o relatório. |
| 30/12/2026 | Logo do Prouni no HTML e no Power BI, com aviso de estudo independente. | Identificar o programa sem parecer um painel oficial. |
| 30/12/2026 | `PARCIAL` em 2020: mantido como 50%. O dicionário do MEC é de 2016 e não pôde ser lido; a lei da época também previa 25%. Pergunta incluída em `PEDIDO-LAI.md`. | Só o MEC pode confirmar. |
| 30/12/2026 | Power BI passou a comparar também a parte integral entre Brasil, MG e BH, ao lado da parte em EAD. | A pergunta do projeto trata das duas; o Power BI só mostrava uma. |
| 30/12/2026 | Tabelas do Power BI redesenhadas, com barras na coluna de bolsas. O clique nas linhas deixou de filtrar os outros visuais; o clique no estado continua filtrando as cidades. | As tabelas pareciam botões e o clique nelas não ajudava a leitura. |

### Resultado ou demonstração

`relatorio.html`, o projeto Power BI em `powerbi/` e os gráficos em `imagens/`. Os números estão no [README](README.md).

### Validação

No [README](README.md#validação): recontagem dos arquivos originais e comparação com o Sisprouni.

### Limitações

No [README](README.md#limitações).

### Uso de IA

A proposta deste projeto foi elaborada e revisada com apoio de IA. Registre aqui o uso durante a execução e como cada sugestão foi verificada.

## Antes de publicar

O README.md atual é a **proposta**. No repositório publicado, ele deve contar o que você **fez**. Renomeie o atual para `PROPOSTA.md` e escreva um novo com:

1. Título e a pergunta
2. Dados: fonte, período, licença
3. Método
4. Resultado, com o seu gráfico ou demonstração
5. Validação
6. Limitações
7. Como reproduzir
8. Uso de IA

Confira também:

- [ ] Não há dado pessoal, senha ou chave em nenhum arquivo
- [ ] Os links abrem
- [ ] Os números do texto batem com os do gráfico ou notebook
- [ ] A imagem de referência não aparece como se fosse o seu resultado

## Se usar um assistente de IA nesta pasta

Cole este pedido para começar:

```
Leia README.md e COMO-TRABALHAR.md. Estou no passo 1. Me ajude a preencher a ficha, uma pergunta por vez.
Não invente dados, fontes nem resultados. Quando não souber, diga. Antes de avançar de passo, me peça para confirmar.
```
