#!/usr/bin/env python3
"""pt.py — CLI para os dados abertos do Portal da Transparencia (CGU).

Nao precisa de chave de API. Baixa os zips de dados abertos direto do bucket
publico da CGU (dadosabertos-download.cgu.gov.br) e trabalha os CSVs localmente.
O site portaldatransparencia.gov.br fica atras de AWS WAF com captcha e nao
serve para scraping; o bucket de download nao tem essa protecao.

Comandos: datasets | descobrir | resolver | baixar | colunas | filtrar | agregar | api
Rode `pt.py <comando> -h` para os detalhes.
"""
import argparse, csv, io, json, os, re, sys, urllib.error, urllib.parse, urllib.request, zipfile
from collections import defaultdict
from datetime import date, timedelta

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")
PORTAL = "https://portaldatransparencia.gov.br/download-de-dados/"
BUCKET = "https://dadosabertos-download.cgu.gov.br/PortalDaTransparencia/saida/"
HERE = os.path.dirname(os.path.abspath(__file__))
CATALOGO = os.path.join(HERE, os.pardir, "references", "datasets.json")

# ------------------------------------------------------------------ HTTP


class _NoRedir(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


_opener = urllib.request.build_opener(_NoRedir)


def _req(url, method="GET"):
    return urllib.request.Request(url, headers={"User-Agent": UA}, method=method)


def via_redirect(slug, periodo, tries=3):
    """Fallback: pergunta ao portal a URL do zip.

    Evite. O portal fica atras de AWS WAF e responde `405 x-amzn-waf-action:
    captcha` depois de algumas dezenas de chamadas. O bucket em BUCKET nao tem
    essa protecao, por isso o caminho padrao e montar a URL pelo template.
    """
    url = PORTAL + (f"{slug}/{periodo}" if periodo else slug)
    for _ in range(tries):
        try:
            r = _opener.open(_req(url), timeout=40)
            loc = r.headers.get("Location")
        except urllib.error.HTTPError as e:
            loc = e.headers.get("Location")
        except Exception:
            loc = None
        if loc:
            return loc
    return None


def resolver(slug, periodo, validar=False):
    """URL do zip no bucket, montada pelo template do catalogo.

    Se o template tiver {x} (data de extracao, caso de `viagens`), varre os
    ultimos dias no bucket para achar o arquivo real. Slug fora do catalogo
    cai no redirect do portal.
    """
    d = catalogo().get(slug)
    if not d or not d.get("template"):
        return via_redirect(slug, periodo)
    tmpl = d["template"]
    if "{x}" in tmpl:
        for i in range(45):
            x = (date.today() - timedelta(days=i)).strftime("%Y%m%d")
            u = BUCKET + tmpl.format(p=periodo, x=x)
            if existe(u)[0] == 200:
                return u
        return None
    url = BUCKET + tmpl.format(p=periodo)
    if validar and existe(url)[0] != 200:
        return None
    return url


def existe(url):
    """(status, tamanho_em_bytes) via HEAD no bucket."""
    try:
        r = urllib.request.urlopen(_req(url, "HEAD"), timeout=40)
        cl = r.headers.get("Content-Length")
        return r.status, int(cl) if cl and cl.isdigit() else None
    except urllib.error.HTTPError as e:
        return e.code, None
    except Exception as e:
        return str(e)[:30], None


def mb(n):
    return f"{n / 1e6:.1f} MB" if isinstance(n, int) else "?"


# ------------------------------------------------------- periodos candidatos

def candidatos(periodicidade=None, n=8):
    """Periodos plausiveis, do mais recente para o mais antigo."""
    hoje = date.today()
    dias = [(hoje - timedelta(days=i)).strftime("%Y%m%d") for i in range(n)]
    meses, y, m = [], hoje.year, hoje.month
    for _ in range(n):
        meses.append(f"{y}{m:02d}")
        m -= 1
        if m == 0:
            y, m = y - 1, 12
    anos = [str(hoje.year - i) for i in range(3)]
    if periodicidade == "diario":
        return dias
    if periodicidade == "mensal":
        return meses
    if periodicidade == "anual":
        return anos
    if periodicidade == "snapshot":
        return dias
    if periodicidade == "unico":
        return [""]
    return dias[:3] + meses[:4] + anos[:2]


# ------------------------------------------------------------------ catalogo

def catalogo():
    try:
        with open(CATALOGO, encoding="utf-8") as fh:
            return json.load(fh)
    except Exception:
        return {}


def cmd_datasets(a):
    cat = catalogo()
    if not cat:
        print("catalogo nao encontrado; use `pt.py descobrir <slug>`", file=sys.stderr)
        return 1
    print(f"{'slug':32s} {'periodicidade':14s} exemplo / observacao")
    print("-" * 96)
    for slug, d in sorted(cat.items()):
        if a.filtro and a.filtro.lower() not in (slug + " " + d.get("desc", "")).lower():
            continue
        print(f"{slug:32s} {d.get('periodicidade', '?'):14s} {d.get('desc', '')}")
    return 0


def cmd_descobrir(a):
    """Acha o periodo mais recente disponivel para um slug."""
    cat = catalogo().get(a.slug, {})
    per = a.periodicidade or cat.get("periodicidade")
    if per == "mensal-com-sufixo":
        sufs = cat.get("sufixos") or [a.sufixo] if a.sufixo else cat.get("sufixos", [])
        if a.sufixo:
            sufs = [a.sufixo]
        pers = [f"{p}_{s}" for s in sufs for p in candidatos("mensal", a.tentativas)]
    else:
        pers = candidatos(per, a.tentativas)
    achou = 0
    for p in pers:
        url = resolver(a.slug, p)
        if not url:
            continue
        st, sz = existe(url)
        if st == 200:
            print(f"OK   {p:10s} {mb(sz):>10s}  {url}")
            achou += 1
            if achou >= a.n:
                return 0
    if not achou:
        print(f"nada encontrado para '{a.slug}' nos periodos testados "
              f"({', '.join(pers[:4])}...)", file=sys.stderr)
        return 1
    return 0


def cmd_resolver(a):
    url = resolver(a.slug, a.periodo)
    if not url:
        print(f"nao consegui montar a URL para '{a.slug}'; veja `pt.py datasets`", file=sys.stderr)
        return 1
    st, sz = existe(url)
    print(f"{st}  {mb(sz):>10s}  {url}")
    return 0 if st == 200 else 1


# ------------------------------------------------------------------ download

def cmd_baixar(a):
    url = resolver(a.slug, a.periodo)
    if not url:
        print(f"nao consegui montar a URL para '{a.slug}'; veja `pt.py datasets`", file=sys.stderr)
        return 1
    st, sz = existe(url)
    if st != 200:
        print(f"arquivo indisponivel ({st}): {url}\n"
              f"tente `pt.py descobrir {a.slug}` para ver periodos validos", file=sys.stderr)
        return 1
    if a.limite_mb and sz and sz / 1e6 > a.limite_mb:
        print(f"zip tem {mb(sz)}, acima do limite de {a.limite_mb} MB "
              f"(use --limite-mb 0 para ignorar)", file=sys.stderr)
        return 1
    os.makedirs(a.dir, exist_ok=True)
    zpath = os.path.join(a.dir, os.path.basename(urllib.parse.urlparse(url).path))
    if not (os.path.exists(zpath) and os.path.getsize(zpath) == sz):
        print(f"baixando {mb(sz)} -> {zpath}", file=sys.stderr)
        with urllib.request.urlopen(_req(url), timeout=600) as r, open(zpath, "wb") as out:
            while True:
                chunk = r.read(1 << 20)
                if not chunk:
                    break
                out.write(chunk)
    else:
        print(f"cache: {zpath}", file=sys.stderr)
    with zipfile.ZipFile(zpath) as z:
        nomes = z.namelist()
        z.extractall(a.dir)
    for n in nomes:
        p = os.path.join(a.dir, n)
        print(p)
        if a.head and p.lower().endswith(".csv"):
            with abrir(p) as fh:
                for i, linha in enumerate(fh):
                    if i >= a.head:
                        break
                    print("   " + linha.rstrip()[:300])
    return 0


# ------------------------------------------------------------------ CSV local

def abrir(path, encoding=None):
    """Os CSVs da CGU sao latin-1 com ';'. Tenta latin-1 e cai para utf-8."""
    if encoding:
        return io.open(path, encoding=encoding, errors="replace", newline="")
    for enc in ("latin-1", "utf-8-sig"):
        try:
            fh = io.open(path, encoding=enc, newline="")
            fh.readline()
            fh.seek(0)
            return fh
        except UnicodeDecodeError:
            continue
    return io.open(path, encoding="latin-1", errors="replace", newline="")


def leitor(path, encoding=None, sep=";"):
    fh = abrir(path, encoding)
    return fh, csv.DictReader(fh, delimiter=sep)


def num_br(s):
    """'1.234,56' -> 1234.56"""
    s = (s or "").strip().replace(".", "").replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return 0.0


def norm(s):
    """Comparacao tolerante a acento/caixa/espaco."""
    import unicodedata
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", s).strip().lower()


def achar_col(campos, alvo):
    a = norm(alvo)
    for c in campos:
        if norm(c) == a:
            return c
    for c in campos:
        if a in norm(c):
            return c
    raise SystemExit(f"coluna '{alvo}' nao existe. disponiveis: {', '.join(campos)}")


def cmd_colunas(a):
    fh, rd = leitor(a.csv, a.encoding, a.sep)
    with fh:
        campos = rd.fieldnames or []
        amostra = next(rd, {})
    for c in campos:
        print(f"{c:48s} ex: {str(amostra.get(c, ''))[:60]}")
    return 0


def cmd_filtrar(a):
    fh, rd = leitor(a.csv, a.encoding, a.sep)
    with fh:
        campos = rd.fieldnames or []
        regras = []
        for expr in a.onde:
            if "~" in expr:
                col, val = expr.split("~", 1)
                regras.append((achar_col(campos, col), norm(val), "contem"))
            elif "=" in expr:
                col, val = expr.split("=", 1)
                regras.append((achar_col(campos, col), norm(val), "igual"))
            else:
                raise SystemExit(f"filtro invalido: {expr} (use COL~texto ou COL=valor)")
        cols = [achar_col(campos, c) for c in a.cols] if a.cols else campos
        out = open(a.out, "w", encoding="utf-8", newline="") if a.out else sys.stdout
        w = csv.DictWriter(out, fieldnames=cols, delimiter=a.sep, extrasaction="ignore")
        w.writeheader()
        n = 0
        for row in rd:
            ok = all((v in norm(row.get(c, ""))) if m == "contem" else (norm(row.get(c, "")) == v)
                     for c, v, m in regras)
            if not ok:
                continue
            w.writerow({c: row.get(c, "") for c in cols})
            n += 1
            if a.limite and n >= a.limite:
                break
        if a.out:
            out.close()
            print(f"{n} linhas -> {a.out}", file=sys.stderr)
        else:
            print(f"{n} linhas", file=sys.stderr)
    return 0


def cmd_agregar(a):
    fh, rd = leitor(a.csv, a.encoding, a.sep)
    with fh:
        campos = rd.fieldnames or []
        gcols = [achar_col(campos, c) for c in a.por] if a.por else []
        vcol = achar_col(campos, a.valor) if a.valor else None
        soma, cont = defaultdict(float), defaultdict(int)
        for row in rd:
            k = tuple(row.get(c, "") for c in gcols) if gcols else ("total",)
            cont[k] += 1
            if vcol:
                soma[k] += num_br(row.get(vcol))
        ordem = sorted(cont, key=lambda k: (-soma[k] if vcol else -cont[k]))
        cab = (gcols or ["grupo"]) + ["registros"] + (["soma"] if vcol else [])
        w = csv.writer(sys.stdout, delimiter=a.sep)
        w.writerow(cab)
        for k in ordem[: a.limite or None]:
            w.writerow(list(k) + [cont[k]] + ([f"{soma[k]:.2f}"] if vcol else []))
    return 0


# --------------------------------------------------- API REST (opcional)

def cmd_api(a):
    chave = (os.environ.get("PORTAL_TRANSPARENCIA_API_KEY")
             or os.environ.get("CHAVE_API_DADOS"))
    if not chave:
        print("modo api exige chave em PORTAL_TRANSPARENCIA_API_KEY "
              "(https://portaldatransparencia.gov.br/api-de-dados/cadastrar-email).\n"
              "Sem chave, use os comandos de download em massa (baixar/filtrar/agregar).",
              file=sys.stderr)
        return 2
    params = {}
    for kv in a.param:
        k, v = kv.split("=", 1)
        params[k] = v
    params.setdefault("pagina", "1")
    path = a.path if a.path.startswith("/") else "/api-de-dados/" + a.path
    url = f"https://api.portaldatransparencia.gov.br{path}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"chave-api-dados": chave, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            print(json.dumps(json.load(r), ensure_ascii=False, indent=1))
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:500]}", file=sys.stderr)
        return 1
    return 0


# ------------------------------------------------------------------ parser

def main(argv=None):
    p = argparse.ArgumentParser(prog="pt.py", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("datasets", help="lista os conjuntos conhecidos")
    s.add_argument("filtro", nargs="?")
    s.set_defaults(f=cmd_datasets)

    s = sub.add_parser("descobrir", help="acha o periodo mais recente disponivel")
    s.add_argument("slug")
    s.add_argument("--periodicidade",
                   choices=["diario", "mensal", "anual", "snapshot", "mensal-com-sufixo"])
    s.add_argument("--sufixo", help="para 'servidores': Servidores_SIAPE, Militares, "
                                    "Pensionistas_SIAPE, Reserva_Reforma_Militares")
    s.add_argument("--n", type=int, default=1, help="quantos periodos listar")
    s.add_argument("--tentativas", type=int, default=8)
    s.set_defaults(f=cmd_descobrir)

    s = sub.add_parser("resolver", help="URL real do zip + tamanho (sem baixar)")
    s.add_argument("slug")
    s.add_argument("periodo", nargs="?", default="")
    s.set_defaults(f=cmd_resolver)

    s = sub.add_parser("baixar", help="baixa e descompacta o zip do periodo")
    s.add_argument("slug")
    s.add_argument("periodo", nargs="?", default="")
    s.add_argument("--dir", default="dados")
    s.add_argument("--head", type=int, default=0, help="mostra N linhas de cada CSV")
    s.add_argument("--limite-mb", dest="limite_mb", type=float, default=500,
                   help="aborta se o zip passar disso (0 = sem limite)")
    s.set_defaults(f=cmd_baixar)

    s = sub.add_parser("colunas", help="lista colunas do CSV com exemplo")
    s.add_argument("csv")
    s.add_argument("--sep", default=";")
    s.add_argument("--encoding")
    s.set_defaults(f=cmd_colunas)

    s = sub.add_parser("filtrar", help="filtra linhas (streaming, aguenta arquivo gigante)")
    s.add_argument("csv")
    s.add_argument("--onde", action="append", default=[], metavar="COL~texto|COL=valor",
                   help="repetivel; ~ = contem, = = igual (ignora acento/caixa)")
    s.add_argument("--cols", nargs="*", help="colunas de saida")
    s.add_argument("--out")
    s.add_argument("--limite", type=int, default=0)
    s.add_argument("--sep", default=";")
    s.add_argument("--encoding")
    s.set_defaults(f=cmd_filtrar)

    s = sub.add_parser("agregar", help="conta e soma agrupando por colunas")
    s.add_argument("csv")
    s.add_argument("--por", nargs="*", help="colunas de agrupamento")
    s.add_argument("--valor", help="coluna numerica a somar (formato BR)")
    s.add_argument("--limite", type=int, default=30)
    s.add_argument("--sep", default=";")
    s.add_argument("--encoding")
    s.set_defaults(f=cmd_agregar)

    s = sub.add_parser("api", help="chama a API REST (precisa de chave; opcional)")
    s.add_argument("path")
    s.add_argument("param", nargs="*", metavar="chave=valor")
    s.set_defaults(f=cmd_api)

    a = p.parse_args(argv)
    return a.f(a)


if __name__ == "__main__":
    sys.exit(main())
