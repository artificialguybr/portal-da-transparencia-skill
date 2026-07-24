#!/usr/bin/env python3
"""site.py — consulta as APIs internas do site do Portal da Transparencia.

Nao usa chave de API. O site fica atras de AWS WAF (`x-amzn-waf-action:
challenge`), que um browser stealth resolve silenciosamente; o cookie
`aws-waf-token` resultante e reaproveitado em requests HTTP normais.

    token      pega/renova o aws-waf-token (Camoufox headless)
    consulta   chama /<tema>/consulta/resultado e devolve JSON/CSV paginado
    capturar   descobre o endpoint e os parametros de uma pagina de consulta
    pagina     texto visivel de uma pagina (para ler o que nao e JSON)

Requer: camoufox (browser stealth) e curl_cffi (impersonate de TLS).
Complementa pt.py: use pt.py para series historicas em massa e site.py para
consulta filtrada, inclusive contratos/convenios, que nao tem zip publicado.
"""
import argparse, csv, json, os, sys, time, urllib.parse as up

HERE = os.path.dirname(os.path.abspath(__file__))
CONSULTAS = os.path.join(HERE, os.pardir, "references", "consultas.json")
CACHE = os.path.expanduser("~/.cache/portal-transparencia")
TOKEN = os.path.join(CACHE, "waf-token.json")
BASE = "https://portaldatransparencia.gov.br"
# O token vale bem mais que isso na pratica, mas renovar e barato (~15 s).
TTL = 45 * 60

XHR = {"accept": "application/json, text/javascript, */*; q=0.01",
       "x-requested-with": "XMLHttpRequest",
       "accept-language": "pt-BR,pt;q=0.9"}


def catalogo():
    try:
        with open(CONSULTAS, encoding="utf-8") as fh:
            return json.load(fh)
    except Exception:
        return {}


# ------------------------------------------------------------------- token

def novo_token(url=BASE + "/despesas/favorecido", espera=8, ciclos=10):
    """Abre a pagina num browser stealth ate o desafio do WAF passar."""
    try:
        from camoufox.sync_api import Camoufox
    except ImportError:
        sys.exit("camoufox nao instalado: pip install camoufox && camoufox fetch")
    with Camoufox(headless=True, locale="pt-BR", os="macos", humanize=True) as b:
        pg = b.new_page()
        pg.goto(url, wait_until="domcontentloaded", timeout=90000)
        for _ in range(ciclos):
            pg.wait_for_timeout(espera * 1000 // ciclos + 1500)
            if "confirmar que você é humano" not in pg.content():
                break
        else:
            sys.exit("o WAF nao liberou; tente de novo ou use headless=False")
        for c in pg.context.cookies():
            if c["name"] == "aws-waf-token":
                os.makedirs(CACHE, exist_ok=True)
                with open(TOKEN, "w") as fh:
                    json.dump({"token": c["value"], "ts": time.time()}, fh)
                return c["value"]
    sys.exit("passou no desafio mas nao achei o cookie aws-waf-token")


def token(forcar=False):
    if not forcar:
        try:
            with open(TOKEN) as fh:
                d = json.load(fh)
            if time.time() - d["ts"] < TTL:
                return d["token"]
        except Exception:
            pass
    print("renovando aws-waf-token (browser stealth, ~15 s)...", file=sys.stderr)
    return novo_token()


def sessao(tok):
    try:
        from curl_cffi import requests
    except ImportError:
        sys.exit("curl_cffi nao instalado: pip install curl_cffi")
    s = requests.Session(impersonate="chrome124")
    s.cookies.set("aws-waf-token", tok, domain="portaldatransparencia.gov.br")
    return s


# ---------------------------------------------------------------- consulta

def _get(s, url, referer):
    h = dict(XHR, referer=referer)
    r = s.get(url, headers=h, timeout=90)
    if r.status_code == 200 and "json" in r.headers.get("content-type", ""):
        return r.json()
    return None


def cmd_consulta(a):
    cat = catalogo()
    if a.tema in cat:
        c = cat[a.tema]
        endpoint, referer = c["endpoint"], c["pagina"]
        params = {k: v for k, v in c["params"].items() if k != "_"}
    elif a.tema.startswith("http"):
        endpoint = a.tema if a.tema.endswith("/resultado") else a.tema + "/resultado"
        referer = endpoint.rsplit("/resultado", 1)[0]
        params = {"paginacaoSimples": "true", "direcaoOrdenacao": "desc", "offset": "0"}
    else:
        sys.exit(f"tema '{a.tema}' desconhecido. conhecidos: {', '.join(cat)}\n"
                 f"para um novo, rode `site.py capturar <url da pagina de consulta>`")
    for kv in a.p:
        k, v = kv.split("=", 1)
        params[k] = v
    params["tamanhoPagina"] = str(a.tam)

    tok = token()
    s = sessao(tok)
    linhas, renovou = [], False
    for i in range(a.paginas):
        params["offset"] = str(i * a.tam)
        url = endpoint + "?" + up.urlencode(params)
        d = _get(s, url, referer)
        if d is None and not renovou:            # token expirou: uma renovacao
            renovou = True
            s = sessao(token(forcar=True))
            d = _get(s, url, referer)
        if d is None:
            print(f"falhou na pagina {i + 1} (WAF ou filtro invalido)", file=sys.stderr)
            break
        lote = d.get("data") or []
        linhas.extend(lote)
        print(f"pagina {i + 1}: {len(lote)} registros (total {len(linhas)})", file=sys.stderr)
        if len(lote) < a.tam:
            break
        time.sleep(a.pausa)

    if not linhas:
        return 1
    if a.csv:
        cols, out = [], (open(a.out, "w", encoding="utf-8", newline="") if a.out else sys.stdout)
        for r in linhas:
            for k in r:
                if k not in cols:
                    cols.append(k)
        w = csv.DictWriter(out, fieldnames=cols, delimiter=";", extrasaction="ignore")
        w.writeheader()
        for r in linhas:
            w.writerow({k: ("" if r.get(k) is None else r.get(k)) for k in cols})
        if a.out:
            out.close()
    else:
        txt = json.dumps(linhas, ensure_ascii=False, indent=1)
        if a.out:
            open(a.out, "w", encoding="utf-8").write(txt)
        else:
            print(txt)
    if a.out:
        print(f"{len(linhas)} registros -> {a.out}", file=sys.stderr)
    return 0


# ---------------------------------------------------------------- capturar

def cmd_capturar(a):
    try:
        from camoufox.sync_api import Camoufox
    except ImportError:
        sys.exit("camoufox nao instalado")
    pego = []
    with Camoufox(headless=True, locale="pt-BR", os="macos", humanize=True) as b:
        pg = b.new_page()
        pg.on("request", lambda r: pego.append(r.url) if "/resultado" in r.url else None)
        pg.goto(a.url, wait_until="domcontentloaded", timeout=90000)
        pg.wait_for_timeout(a.espera * 1000)
        titulo = pg.title()
        for c in pg.context.cookies():
            if c["name"] == "aws-waf-token":
                os.makedirs(CACHE, exist_ok=True)
                json.dump({"token": c["value"], "ts": time.time()}, open(TOKEN, "w"))
    if not pego:
        print(f"nenhum XHR /resultado nesta pagina (title={titulo!r}).\n"
              "Ou a pagina exige preencher filtro antes de buscar, ou nao usa esse padrao.",
              file=sys.stderr)
        return 1
    u = pego[0]
    params = {k: v for k, v in up.parse_qsl(up.urlparse(u).query) if k != "_"}
    reg = {"pagina": a.url, "endpoint": u.split("?")[0], "params": params}
    print(json.dumps(reg, ensure_ascii=False, indent=1))
    if a.salvar:
        cat = catalogo()
        cat[a.salvar] = reg
        json.dump(cat, open(CONSULTAS, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"\nsalvo como tema '{a.salvar}' em references/consultas.json", file=sys.stderr)
    return 0


def cmd_pagina(a):
    try:
        from camoufox.sync_api import Camoufox
    except ImportError:
        sys.exit("camoufox nao instalado")
    with Camoufox(headless=True, locale="pt-BR", os="macos", humanize=True) as b:
        pg = b.new_page()
        pg.goto(a.url, wait_until="domcontentloaded", timeout=90000)
        for _ in range(8):
            pg.wait_for_timeout(2500)
            if "confirmar que você é humano" not in pg.content():
                break
        print(pg.inner_text("body")[: a.limite])
    return 0


def cmd_token(a):
    print(token(forcar=a.forcar)[:60] + "...")
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(prog="site.py", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("token", help="pega/renova o aws-waf-token")
    s.add_argument("--forcar", action="store_true")
    s.set_defaults(f=cmd_token)

    s = sub.add_parser("consulta", help="consulta um tema e devolve os registros")
    s.add_argument("tema", help="tema do catalogo (site.py consulta -h) ou URL da consulta")
    s.add_argument("--p", action="append", default=[], metavar="chave=valor",
                   help="filtro; repetivel. ex: --p assinaturaDe=01/01/2026")
    s.add_argument("--paginas", type=int, default=1)
    s.add_argument("--tam", type=int, default=500, help="registros por pagina (max ~500)")
    s.add_argument("--pausa", type=float, default=1.0)
    s.add_argument("--csv", action="store_true")
    s.add_argument("--out")
    s.set_defaults(f=cmd_consulta)

    s = sub.add_parser("capturar", help="descobre endpoint+parametros de uma pagina")
    s.add_argument("url")
    s.add_argument("--espera", type=int, default=9)
    s.add_argument("--salvar", metavar="NOME", help="grava no catalogo com esse nome")
    s.set_defaults(f=cmd_capturar)

    s = sub.add_parser("pagina", help="texto visivel de uma pagina")
    s.add_argument("url")
    s.add_argument("--limite", type=int, default=4000)
    s.set_defaults(f=cmd_pagina)

    a = p.parse_args(argv)
    return a.f(a)


if __name__ == "__main__":
    sys.exit(main())
