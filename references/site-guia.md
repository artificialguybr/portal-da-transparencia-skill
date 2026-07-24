# Guia do site (para o usuário fazer no navegador)

O site tem captcha de bot (AWS WAF), então agente nenhum consegue navegar nele —
mas ele é o melhor caminho para consulta pontual ("quanto ganha o servidor X",
"essa empresa está inidônea?") e para os temas que não têm zip de download em
massa (contratos, convênios, imóveis funcionais, renúncias fiscais).

Quando for esse o caminho, entregue ao usuário: o link da consulta, quais filtros
preencher e o que ele deve copiar de volta para você.

## Estrutura

Cada tema tem um hub `…/lista-consultas` que lista as consultas disponíveis:

| Tema | Hub |
|---|---|
| Despesas públicas | https://portaldatransparencia.gov.br/despesas/lista-consultas |
| Servidores e remuneração | https://portaldatransparencia.gov.br/servidores/lista-consultas |
| Licitações e contratos | https://portaldatransparencia.gov.br/licitacoes/lista-consultas |
| Convênios e transferências | https://portaldatransparencia.gov.br/convenios/lista-consultas |
| Cartões de pagamento | https://portaldatransparencia.gov.br/cartoes |
| Benefícios ao cidadão | https://portaldatransparencia.gov.br/beneficios |
| Sanções | https://portaldatransparencia.gov.br/sancoes |
| Receitas | https://portaldatransparencia.gov.br/receitas |
| Emendas parlamentares | https://portaldatransparencia.gov.br/emendas |
| Viagens a serviço | https://portaldatransparencia.gov.br/viagens |
| Imóveis funcionais | https://portaldatransparencia.gov.br/imoveis-funcionais |
| Dados abertos (zips) | https://portaldatransparencia.gov.br/download-de-dados |

Consultas de uso frequente com link direto:

- **Quanto um CNPJ/CPF recebeu da União**:
  https://portaldatransparencia.gov.br/despesas/favorecido
- **Busca de pessoa física / jurídica** (agrega tudo que o portal tem sobre
  aquele CPF/CNPJ — benefícios, contratos, sanções, cargo público):
  https://portaldatransparencia.gov.br/pessoa-fisica/busca ·
  https://portaldatransparencia.gov.br/pessoa-juridica/busca
- **Busca de servidor** (nome ou CPF → cargo, órgão, remuneração mês a mês):
  https://portaldatransparencia.gov.br/servidores/busca-servidor
- **Painéis** (visão agregada já pronta, boa para ordem de grandeza):
  https://portaldatransparencia.gov.br/painéis

Se algum link desses tiver mudado, mande o usuário ao hub do tema — a navegação
por `lista-consultas` é estável.

## Como orientar o usuário

1. Abra a consulta do tema.
2. Clique em **Adicionar filtro** (barra lateral esquerda) e escolha os filtros —
   período, órgão, favorecido, UF, valor. A maioria das consultas exige pelo
   menos um filtro de período.
3. Ajuste as colunas em **Alterar colunas**, se a informação desejada não estiver
   na tabela.
4. **Baixar** (botão no topo direito da tabela de resultados) gera o CSV só do
   recorte filtrado — é isso que ele deve mandar de volta para você analisar.
   Peça o arquivo, não um print: com o CSV em mãos você usa
   `pt.py colunas / filtrar / agregar` normalmente.

Detalhe importante para o filtro de período: as consultas de despesa costumam
limitar a janela (documentos, por exemplo, aceitam **um único dia** por consulta);
cartões aceitam até 12 meses. Se o usuário reclamar de erro no filtro, quase
sempre é a janela grande demais.

## Pedido de informação (quando o dado não está publicado)

Se nem o site nem os dados abertos têm a informação, o caminho é a Lei de Acesso
à Informação: **Fala.BR** — https://falabr.cgu.gov.br — onde o cidadão registra
pedido de acesso a qualquer órgão federal, com prazo legal de resposta de 20 dias
(prorrogável por 10). Vale sugerir isso quando o usuário quer dado individualizado
que o portal só publica agregado.
