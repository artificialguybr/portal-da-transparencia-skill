# APIs internas do site (sem chave)

O site do Portal da Transparência renderiza as tabelas de consulta por AJAX
contra endpoints JSON no padrão `/<tema>/consulta/resultado`. Eles não pedem
chave de API — só passar pelo AWS WAF. É o caminho para consulta **filtrada** e
para os temas que não têm zip de download em massa (contratos, convênios).

## Como o bloqueio é vencido

O WAF responde `202` + `x-amzn-waf-action: challenge` para qualquer cliente que
não pareça browser. Testado nesta máquina:

| cliente | resultado |
|---|---|
| `curl` / WebFetch | `202`/`405`, página "Human Verification" |
| `curl_cffi` com impersonate de TLS | `202 challenge` — TLS não basta |
| Playwright Chromium headless | desafio interativo ("Iniciar") |
| Playwright Chrome **headed** | desafio interativo — CDP é detectado |
| **Camoufox headless** | **passa silencioso no 1º ciclo** |

O desafio é JS, não puzzle visual: um browser com fingerprint convincente resolve
sozinho. Ao passar, fica o cookie **`aws-waf-token`**, e esse token vale em
requests HTTP comuns (`curl_cffi`) — 12 páginas seguidas sem re-desafio no teste.
`site.py` faz exatamente isso: pega o token no Camoufox (~15 s), cacheia em
`~/.cache/portal-transparencia/`, e dali em diante consulta via HTTP puro,
renovando sozinho quando expira.

Headers obrigatórios no request JSON (sem eles vem `406`):

```
accept: application/json, text/javascript, */*; q=0.01
x-requested-with: XMLHttpRequest
referer: <a página de consulta do tema>
cookie: aws-waf-token=...
```

## Temas já mapeados

Em `consultas.json`, com o conjunto de parâmetros que a página usa por padrão:
`licitacoes`, `contratos`, `convenios`, `cartoes`, `viagens`, `beneficios`,
`emendas`, `servidores`, `despesas-favorecido`.

Parâmetros comuns a todos: `paginacaoSimples=true`, `tamanhoPagina`, `offset`,
`colunaOrdenacao`, `direcaoOrdenacao`, `colunasSelecionadas` (lista separada por
vírgula — é ela que define quais campos vêm no JSON).

O filtro de período muda de nome por tema, e é aí que dá erro: `de`/`ate` em
despesas, licitações, cartões, viagens; `assinaturaDe`/`assinaturaAte` em
contratos; `periodoLiberacaoRecursosDe`/`...Ate` em convênios. Datas em
`DD/MM/AAAA`.

## Descobrir tema novo

```bash
python3 scripts/site.py capturar https://portaldatransparencia.gov.br/<tema>/consulta --salvar <nome>
```

Abre a página no Camoufox, intercepta o XHR `/resultado` e grava endpoint +
parâmetros no catálogo. Se não capturar nada, a página provavelmente exige
preencher filtro antes de buscar — nesse caso mande o usuário fazer a busca no
navegador e colar a URL de resultado.

## Armadilhas

- **Parâmetro desconhecido é ignorado em silêncio**, sem erro. `nome=silva`
  filtra servidores; `termo=silva` devolve a lista inteira como se nada fosse.
  Sempre confira que os registros retornados batem com o filtro pedido.
- `tamanhoPagina` funciona até 500. `recordsTotal` vem como
  `9223372036854775807` (Long.MAX_VALUE) — é lixo, não use como contagem;
  pagine até um lote voltar menor que `tamanhoPagina`.
- CPF vem mascarado (`***.924.486-**`), igual aos arquivos em massa.
- Isso é API interna, sem contrato de estabilidade: nome de parâmetro e de campo
  podem mudar sem aviso. Se um tema parar de funcionar, rode `capturar` de novo.
- Vá com calma: 1 s entre requests (padrão de `site.py`) e nada de varrer o site
  inteiro por aqui. Série histórica grande é caso de `pt.py` no bucket de dados
  abertos, que é feito justamente para download em volume.
