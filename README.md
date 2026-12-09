# Relatório financeiro no Power BI — desafio DIO

Primeiro relatório da Formação Power BI Analyst da DIO: três páginas sobre vendas, unidades e lucro de uma base de exemplo da Microsoft.

![Página 3 — Onde está o lucro](docs/img/pagina-3.png)

## Em 30 segundos

O desafio pedia para replicar duas páginas feitas na aula e criar uma terceira com dois mapas e uma pizza. A terceira página responde a uma pergunta simples: **o país que mais vende é o que mais dá lucro?**

| | |
|---|---|
| **De onde parti** | Planilha `Financial Sample.xlsx` (700 linhas de vendas por segmento, país e produto, set/2013 a dez/2014) |
| **O que construí** | Relatório com 3 páginas: produtos e período, países, e onde está o lucro |
| **O que o relatório mostrou** | Os Estados Unidos lideram em vendas (US$ 25,0 mi), mas a França lidera em lucro (US$ 3,8 mi). O governo responde por 67% do lucro. O segmento Enterprise dá prejuízo de US$ 615 mil |
| **Como sei que os números estão certos** | Uma consulta DAX compara seis números do relatório com a soma direta da planilha (todos batem), e um teste em Python confere as tabelas deste README |

> Base pública de exemplo da Microsoft. Os dados são fictícios.

## As páginas

**Página 1 — Produtos e período.** Vendas por produto (pizza), preço médio de venda por produto (área), vendas por período e segmento (colunas, com detalhamento de ano para mês) e um filtro de período.

![Página 1](docs/img/pagina-1.png)

**Página 2 — Países.** Cartões com o total de vendas e de unidades, lucro por país (pizza), lucro por período e vendas por país (colunas).

![Página 2](docs/img/pagina-2.png)

**Página 3 — Onde está o lucro.** A página criada no desafio.

| Visual | O que mostra | Dica de ferramenta |
|---|---|---|
| Mapa "Vendas e unidades por país" | Bolha do tamanho das vendas | Unidades vendidas |
| Mapa "Lucro por país" | Bolha do tamanho do lucro | Vendas e margem, para comparar com o outro mapa |
| Pizza "Lucro por segmento" | Fatia de cada segmento no lucro | Vendas e margem do segmento |
| Barras "Lucro por segmento, com o prejuízo do Enterprise" | O mesmo número, incluindo o valor negativo | Margem |

Os dois mapas ficam lado a lado e no mesmo tamanho, para a diferença entre vender e lucrar aparecer sem precisar ler número.

## O que mudei em relação à aula

- **A pizza esconde prejuízo.** O Enterprise tem lucro de US$ -614.545,62, e o gráfico de pizza não desenha valor negativo: a fatia some e as outras parecem somar 100%. Dá para ver isso no próprio relatório: a pizza mostra o governo com 65% do lucro, porque calcula a fatia só sobre os segmentos com lucro positivo. Contando o prejuízo, a fatia real é de 67%. A pizza continua, porque o desafio pede, e ao lado dela há um gráfico de barras que mostra o Enterprise abaixo de zero.
- **Preço médio no lugar da soma de preços.** Na aula, o gráfico de área somava a coluna `Sale Price`. Somar o preço de cada linha dá um número sem significado, então o relatório usa a medida *Preço médio de venda* (vendas brutas ÷ unidades).
- **Medidas explícitas.** Vendas, Unidades vendidas, Lucro, Preço médio de venda e Margem % ficam na tabela `_Medidas`, cada uma com descrição. Os visuais usam essas medidas, não a soma automática das colunas.
- **Mapa clássico em vez do Azure Maps.** O Azure Maps só aparece com o Power BI conectado a uma conta corporativa, que eu não tenho. O relatório usa o visual de mapa clássico, que funciona sem login. Para ele aparecer, é preciso marcar "Usar visuais de Mapa e Mapa Preenchido" em Arquivo > Opções > Global > Segurança. A Microsoft já anunciou que esse visual vai sair de linha.

## Tratamento dos dados

Feito no Power Query:

- A coluna de vendas vem da planilha como `" Sales"`, com um espaço no começo, e é renomeada para `Sales`.
- Cada coluna recebe o tipo certo (texto, número, data). O ano vinha como texto.
- O mês aparece na ordem do calendário, não na alfabética (`Month Name` ordenado por `Month Number`).

## Conferência dos números

Soma direta da planilha. O arquivo `powerbi/conferencia.dax` compara esses valores com o relatório, e `tests/test_relatorio.py` confere esta tabela contra a planilha.

| País | Vendas (US$) | Unidades | Lucro (US$) |
|---|---:|---:|---:|
| Estados Unidos | 25.029.830,16 | 232.627,5 | 2.995.540,67 |
| Canadá | 24.887.654,89 | 247.428,5 | 3.529.228,88 |
| França | 24.354.172,28 | 240.931,0 | 3.781.020,78 |
| Alemanha | 23.505.340,82 | 201.494,0 | 3.680.388,82 |
| México | 20.949.352,11 | 203.325,0 | 2.907.523,11 |
| **Total** | **118.726.350,26** | **1.125.806,0** | **16.893.702,26** |

| Segmento | Lucro (US$) |
|---|---:|
| Government | 11.388.173,17 |
| Small Business | 4.143.168,50 |
| Channel Partners | 1.316.803,14 |
| Midmarket | 660.103,07 |
| Enterprise | -614.545,62 |

## Publicação

O desafio pedia para publicar o relatório e levá-lo ao PowerPoint. As duas coisas exigem uma conta corporativa ou de escola no Power BI, que eu não tenho. Por isso, a entrega segue a alternativa do próprio desafio: o projeto salvo, em dois formatos: `.pbix` para abrir direto e PBIP para ver as mudanças no Git.

## Como abrir

O jeito mais simples é abrir `powerbi/RelatorioFinanceiro.pbix` no Power BI Desktop. Para os mapas aparecerem, marque "Usar visuais de Mapa e Mapa Preenchido" em Arquivo > Opções > Global > Segurança.

Para abrir o projeto em PBIP:

1. Clone o repositório.
2. Abra `powerbi/RelatorioFinanceiro.pbip` no Power BI Desktop.
3. Se a pasta for diferente de `C:\Users\user\Documents\dio-powerbi-relatorio-financeiro\`, ajuste o parâmetro **PastaProjeto** em Transformar dados e clique em Atualizar.

Para rodar o teste: `pip install pandas openpyxl pytest` e depois `python -m pytest tests/`.

## Arquivos

```
dados/Financial Sample.xlsx      base do curso
powerbi/RelatorioFinanceiro.pbix relatório pronto para abrir
powerbi/RelatorioFinanceiro.pbip projeto do Power BI (formato PBIP, legível no Git)
powerbi/conferencia.dax          consulta que confere o relatório contra a planilha
tests/test_relatorio.py          teste dos campos dos visuais e das tabelas do README
docs/img/                        prints das páginas
```

Baseado no repositório da professora [julianazanelatto/power_bi_analyst](https://github.com/julianazanelatto/power_bi_analyst).

## Sobre o uso de IA

Este projeto foi montado com o Claude: ele gerou os arquivos do Power BI (modelo, medidas e páginas), os testes e este README a partir do roteiro do desafio, e conferiu os números no Power BI Desktop. Vou refazer a página 3 por conta própria no Power BI Desktop e atualizar esta nota.
