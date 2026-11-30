"""Gera docs/index.html a partir dos arquivos Markdown em conteudo/.

Uso:  python tools/build.py      (requer o pacote `markdown`: pip install markdown)
"""
import html
import json
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "conteudo"
OUT = ROOT / "docs" / "index.html"

ALT_RE = re.compile(r"^\(([a-e])\)\s+(.*)$")


def fix_blocks(text: str) -> str:
    """Insere linha em branco antes de listas/tabelas que vêm logo após um parágrafo."""
    out, in_code, prev = [], False, ""
    for line in text.split("\n"):
        if line.strip().startswith("```"):
            if not in_code and prev.strip():
                out.append("")
            in_code = not in_code
            out.append(line)
            prev = line
            continue
        if not in_code:
            is_list = re.match(r"^\s*([-*] |\d+\. )", line)
            is_table = line.startswith("|")
            prev_list = re.match(r"^\s*([-*] |\d+\. )", prev) or prev.startswith("|")
            if (is_list or is_table) and prev.strip() and not prev_list and not prev.startswith("  "):
                out.append("")
        out.append(line)
        prev = line
    return "\n".join(out)


def alts_to_html(text: str, parts: bool = False) -> str:
    """Converte linhas '(a) ...' consecutivas numa lista de alternativas
    (ou de itens de uma discursiva, quando parts=True: não clicáveis)."""
    out, buf, in_code = [], [], False

    def flush():
        if buf:
            out.append("")
            if parts:
                out.append('<ol class="alts parts">' + "".join(
                    f'<li><span class="alt-l">{l})</span> {md_inline(t)}</li>' for l, t in buf) + "</ol>")
            else:
                out.append('<ol class="alts">' + "".join(
                    f'<li data-l="{l}" tabindex="0" role="button"><span class="alt-l">{l})</span> {md_inline(t)}</li>' for l, t in buf) + "</ol>")
            out.append("")
            buf.clear()

    lines = []
    for line in text.split("\n"):
        if line.strip().startswith("```"):
            in_code = not in_code
        if not in_code and line.strip().startswith("(a) "):
            # várias alternativas na mesma linha: quebra em uma por linha
            lines.extend(re.split(r"\s+(?=\([b-e]\)\s)", line.strip()))
        else:
            lines.append(line)
    in_code = False
    for line in lines:
        if line.strip().startswith("```"):
            in_code = not in_code
        m = ALT_RE.match(line.strip()) if not in_code else None
        if m:
            buf.append((m.group(1), m.group(2)))
        else:
            flush()
            out.append(line)
    flush()
    return "\n".join(out)


def md_inline(t: str) -> str:
    h = markdown.markdown(t, extensions=["extra"])
    return re.sub(r"^<p>(.*)</p>$", r"\1", h.strip(), flags=re.S)


def mark_decision_tables(h: str) -> str:
    """Tabelas cujas células (fora a 1ª coluna) são só S, N, X, – ou vazias ganham a classe dt (centralizadas)."""
    def fix(m):
        t = m.group(0)
        cells = re.findall(r"<td>(.*?)</td>", t)
        rows = re.findall(r"<tr>(.*?)</tr>", t, flags=re.S)
        body = [re.findall(r"<td>(.*?)</td>", r)[1:] for r in rows]
        vals = [c.strip() for r in body for c in r]
        if vals and all(v in ("", "S", "N", "X", "–", "-") for v in vals):
            return t.replace("<table>", '<table class="dt">', 1)
        return t
    return re.sub(r"<table>.*?</table>", fix, h, flags=re.S)


def md(text: str) -> str:
    return mark_decision_tables(markdown.markdown(fix_blocks(text), extensions=["extra", "sane_lists"]))


def parse(path: Path):
    raw = path.read_text(encoding="utf-8")
    lines = raw.split("\n")
    title = lines[0].lstrip("# ").strip()
    meta = {"slides": "", "lista": ""}
    i = 1
    while i < len(lines) and re.match(r"^(slides|lista):", lines[i]):
        k, v = lines[i].split(":", 1)
        meta[k] = v.strip()
        i += 1
    body = "\n".join(lines[i:])
    resumo, _, lista = body.partition("\n## Lista")
    resumo = resumo.replace("## Resumo", "", 1).strip()
    questions = []
    for block in re.split(r"\n### ", "\n" + lista)[1:]:
        head, _, rest = block.partition("\n")
        enun, _, resp = rest.partition("\n>>>")
        m = re.match(r"\*\*\(([a-e])\)", resp.strip())
        has_alts = re.search(r"^\(a\) ", enun, re.M)
        # discursiva com itens (a), (b)...: a resolução responde item por item
        parts = len(re.findall(r"(?m)^\*\*\([a-e]\)", resp.strip())) > 1
        questions.append({"id": head.strip(), "q": md(alts_to_html(enun.strip(), parts)), "a": md(resp.strip()),
                          "ans": m.group(1) if (m and has_alts and not parts) else ""})
    return {"slug": path.stem, "title": title, "meta": meta, "resumo": md(resumo), "questions": questions}


def files_links(names: str, sub: str) -> str:
    return " ".join(
        f'<span class="pdf">{"📄 Slides: " if sub == "slides" else "📝 Lista: "}{html.escape(n.strip())}</span>'
        for n in names.split(";") if n.strip())


def short_label(label: str) -> str:
    """'Aulas 12 a 14' -> '12–14', 'Aulas 6 e 7' -> '6·7', 'Aula 2' -> '2'."""
    nums = re.findall(r"\d+", label)
    if len(nums) < 2:
        return nums[0] if nums else "•"
    return f"{nums[0]}–{nums[-1]}" if " a " in label else "·".join(nums)


def hue(i: int, n: int) -> int:
    # cores espalhadas pelo círculo, vizinhas bem diferentes
    return round((i * 137.5 + 220) % 360)


def build():
    topics = [parse(p) for p in sorted(SRC.glob("[0-9][0-9]_*.md"))]
    for i, t in enumerate(topics):
        label, _, name = t["title"].partition(" — ")
        t.update(label=label, name=name or label, short=short_label(label), h=hue(i, len(topics)))

    essencial = (SRC / "essencial.md").read_text(encoding="utf-8")
    ess_title, _, ess_body = essencial.partition("\n")
    ess_title = ess_title.lstrip("# ").strip()
    ess_html = md(ess_body)
    ess_heads = re.findall(r"<h2>(.*?)</h2>", ess_html)
    # envolve cada seção do essencial num cartão colorido com âncora
    parts = re.split(r"<h2>.*?</h2>", ess_html)
    ess_cards = [f'<div class="md">{parts[0]}</div>'] if parts[0].strip() else []
    for k, (hd, body) in enumerate(zip(ess_heads, parts[1:]), 1):
        hd_txt = re.sub(r"^\d+\.\s*", "", hd)
        ess_cards.append(
            f'<article class="topic ess" id="ess-{k}" style="--h:{hue(k + 3, 12)}">'
            f'<header class="thead"><span class="chip">{k}</span><h2>{hd_txt}</h2></header>'
            f'<div class="md">{body}</div></article>')

    def dot(t):
        return f'<span class="dot" style="--h:{t["h"]}">{t["short"]}</span>'

    nav_res = "".join(
        f'<a href="#res-{t["slug"]}" data-k="{html.escape(t["title"].lower())}">{dot(t)}<span class="nm">{html.escape(t["name"])}</span></a>'
        for t in topics)
    nav_ess = "".join(
        f'<a href="#ess-{k}" data-k="{html.escape(re.sub("<.*?>", "", h).lower())}"><span class="dot" style="--h:{hue(k + 3, 12)}">{k}</span>'
        f'<span class="nm">{re.sub(r"^\d+\.\s*", "", h)}</span></a>'
        for k, h in enumerate(ess_heads, 1))
    nav_lis = "".join(
        f'<a href="#lis-{t["slug"]}" data-k="{html.escape(t["title"].lower())}" data-lis="{t["slug"]}">{dot(t)}'
        f'<span class="nm">{html.escape(t["name"])}<span class="bar"><i></i></span></span>'
        f'<small class="prog">0/{len(t["questions"])}</small></a>'
        for t in topics if t["questions"])

    with_q = [t for t in topics if t["questions"]]

    def pager(seq, idx, prefix):
        out = []
        if idx > 0:
            p = seq[idx - 1]
            out.append(f'<a class="pg prev" href="#{prefix}-{p["slug"]}" style="--h:{p["h"]}">← {html.escape(p["label"])}</a>')
        else:
            out.append("<span></span>")
        if idx < len(seq) - 1:
            n = seq[idx + 1]
            out.append(f'<a class="pg next" href="#{prefix}-{n["slug"]}" style="--h:{n["h"]}">{html.escape(n["label"])} →</a>')
        return f'<nav class="pager">{"".join(out)}</nav>'

    sec_res = []
    for i, t in enumerate(topics):
        links = files_links(t["meta"]["slides"], "slides")
        golist = (f'<a class="golist" href="#lis-{t["slug"]}">✏️ Praticar: {len(t["questions"])} questões</a>'
                  if t["questions"] else '<span class="golist none">sem lista</span>')
        sec_res.append(f'''<article class="topic" id="res-{t["slug"]}" style="--h:{t["h"]}">
<header class="thead"><span class="chip">{html.escape(t["label"])}</span><h2>{html.escape(t["name"])}</h2>{golist}</header>
<div class="files">{links}</div>
<div class="md">{t["resumo"]}</div>
{pager(topics, i, "res")}
</article>''')

    sec_lis = []
    total = 0
    for i, t in enumerate(with_q):
        qs = []
        for q in t["questions"]:
            total += 1
            qid = f'{t["slug"]}-{q["id"]}'
            ans = f' data-ans="{q["ans"]}"' if q["ans"] else ""
            qs.append(f'''<div class="q" id="q-{html.escape(qid)}" data-q="{html.escape(qid)}"{ans}>
<div class="qhead"><span class="qn">{html.escape(q["id"])}</span>
<span class="marks"><button class="mk ok" title="Acertei">✓</button><button class="mk bad" title="Errei / revisar">✗</button></span></div>
<div class="md">{q["q"]}</div>
<details><summary>Ver resolução</summary><div class="verdict"></div><div class="ans md">{q["a"]}</div></details>
</div>''')
        lista_link = files_links(t["meta"]["lista"], "listas")
        sec_lis.append(f'''<article class="topic" id="lis-{t["slug"]}" data-lis="{t["slug"]}" style="--h:{t["h"]}">
<header class="thead"><span class="chip">{html.escape(t["label"])}</span><h2>{html.escape(t["name"])}</h2><a class="golist" href="#res-{t["slug"]}">📚 Rever resumo</a></header>
<div class="files">{lista_link} <span class="prog-txt"></span></div>
{''.join(qs)}
{pager(with_q, i, "lis")}
</article>''')

    hub = f'''<div class="hub">
<a class="hubcard c-res" href="#resumos"><b>📚 Resumos</b><span>{len(topics)} aulas, na ordem do curso</span></a>
<a class="hubcard c-ess" href="#essencial"><b>⭐ O essencial</b><span>{len(ess_heads)} blocos para revisar no fim</span></a>
<a class="hubcard c-lis" href="#listas"><b>✏️ Listas</b><span>{total} questões com resolução escondida</span></a>
</div>'''

    page = (TEMPLATE.replace("%%NAV_RES%%", nav_res).replace("%%NAV_ESS%%", nav_ess).replace("%%NAV_LIS%%", nav_lis)
            .replace("%%HUB%%", hub).replace("%%RESUMOS%%", "\n".join(sec_res)).replace("%%ESSENCIAL%%", "\n".join(ess_cards))
            .replace("%%LISTAS%%", "\n".join(sec_lis)).replace("%%TOTAL%%", str(total))
            .replace("%%ESS_TITLE%%", html.escape(ess_title)))
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(page, encoding="utf-8")
    print(f"ok: {OUT} — {len(topics)} tópicos, {total} questões")


TEMPLATE = r"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Prova QoS — COS482 Qualidade de Software</title>
<style>
:root{--bg:#f6f5fb;--fg:#1c1d26;--muted:#5d6172;--card:#fff;--line:#e3e1ee;--code:#f1f0f7;
--Ls:42%;--Lsoft:95.5%;--Lmid:88%;--top:58px;--side:290px;
--ok:#16834a;--ok-soft:#e3f5ea;--bad:#c62828;--bad-soft:#fdeaea;
--res:#4f46e5;--ess:#d97706;--lis:#0d9488}
@media (prefers-color-scheme:dark){:root{--bg:#121320;--fg:#e8e8f0;--muted:#a0a3b5;--card:#1b1d2c;--line:#2c2f44;--code:#24273a;
--Ls:72%;--Lsoft:19%;--Lmid:28%;--ok:#5fd394;--ok-soft:#14301f;--bad:#ff8a80;--bad-soft:#3a1b1d;
--res:#a5a1ff;--ess:#fbbf24;--lis:#5eead4}}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:calc(var(--top) + 14px)}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.62 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
a{color:inherit}
/* ---------- barra superior ---------- */
.topbar{position:fixed;inset:0 0 auto 0;height:var(--top);z-index:20;display:flex;align-items:center;gap:14px;padding:0 18px;
color:#fff;background:linear-gradient(100deg,#4338ca 0%,#7c3aed 38%,#db2777 72%,#f59e0b 100%);box-shadow:0 2px 14px #3b1d7a33}
.brand{font-weight:800;letter-spacing:.01em;white-space:nowrap;text-decoration:none;font-size:16px}
.brand small{font-weight:500;opacity:.85;margin-left:6px}
.tabs{display:flex;gap:6px;margin-left:12px}
.tabs a{text-decoration:none;padding:6px 14px;border-radius:999px;font-weight:600;font-size:14px;background:#ffffff1f;transition:.15s}
.tabs a:hover{background:#ffffff3a}
.tabs a.on{background:#fff;color:#4338ca}
.pill{margin-left:auto;background:#00000026;border-radius:999px;padding:5px 12px;font-size:13px;white-space:nowrap;font-variant-numeric:tabular-nums}
#menu{display:none;border:none;background:#ffffff2a;color:#fff;border-radius:8px;padding:6px 10px;font-size:18px;cursor:pointer}
/* ---------- índice lateral ---------- */
aside{position:fixed;top:var(--top);bottom:0;left:0;width:var(--side);overflow-y:auto;padding:14px 12px 40px;background:var(--card);border-right:1px solid var(--line)}
.search{width:100%;border:1px solid var(--line);background:var(--bg);color:var(--fg);border-radius:10px;padding:8px 12px;font-size:14px;margin-bottom:6px;outline:none}
.search:focus{border-color:#7c3aed;box-shadow:0 0 0 3px #7c3aed26}
.grp{margin-top:10px}
.grp>summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:8px;font-size:12px;font-weight:800;letter-spacing:.07em;text-transform:uppercase;
padding:7px 10px;border-radius:8px;color:#fff;user-select:none}
.grp>summary::-webkit-details-marker{display:none}
.grp>summary::after{content:"▾";margin-left:auto;transition:.15s}
.grp:not([open])>summary::after{transform:rotate(-90deg)}
.g-res>summary{background:var(--res)}.g-ess>summary{background:var(--ess)}.g-lis>summary{background:var(--lis)}
@media (prefers-color-scheme:dark){.grp>summary{color:#14151f}}
.grp a{display:flex;align-items:center;gap:9px;text-decoration:none;font-size:13.5px;padding:5px 8px;border-radius:8px;line-height:1.3;margin:2px 0;border-left:3px solid transparent}
.grp a:hover{background:var(--code)}
.grp a.on{background:hsl(var(--h,260) 80% var(--Lsoft));border-left-color:hsl(var(--h,260) 70% var(--Ls));font-weight:600}
.grp a .nm{flex:1;min-width:0}
.dot{flex:none;min-width:30px;height:22px;padding:0 6px;border-radius:7px;display:inline-grid;place-items:center;font-size:11.5px;font-weight:800;
color:#fff;background:hsl(var(--h) 68% 48%)}
.prog{color:var(--muted);font-variant-numeric:tabular-nums;font-size:11.5px}
.bar{display:block;height:3px;background:var(--line);border-radius:3px;margin-top:4px;overflow:hidden}
.bar i{display:block;height:100%;width:0;background:var(--ok);transition:width .3s}
.nohit{display:none!important}
/* ---------- conteúdo ---------- */
main{margin-left:var(--side);padding:calc(var(--top) + 26px) 40px 140px}
.wrap{max-width:940px;margin:0 auto}
.hero{border-radius:18px;padding:26px 30px;color:#fff;background:linear-gradient(120deg,#4338ca,#7c3aed 45%,#db2777);box-shadow:0 10px 30px #6d28d933}
.hero h1{margin:0;font-size:30px}.hero p{margin:6px 0 0;opacity:.92}
.hub{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:18px 0 6px}
.hubcard{display:flex;flex-direction:column;gap:2px;text-decoration:none;border-radius:14px;padding:16px 18px;background:var(--card);border:1px solid var(--line);border-top:5px solid;transition:.15s}
.hubcard:hover{transform:translateY(-2px);box-shadow:0 8px 20px #0000001a}
.hubcard b{font-size:17px}.hubcard span{color:var(--muted);font-size:13.5px}
.c-res{border-top-color:var(--res)}.c-ess{border-top-color:var(--ess)}.c-lis{border-top-color:var(--lis)}
.part{margin-top:56px}
.parthead{display:flex;align-items:center;gap:14px;padding:16px 22px;border-radius:14px;color:#fff;margin-bottom:6px}
.parthead h1{margin:0;font-size:25px}.parthead p{margin:2px 0 0;opacity:.9;font-size:14.5px}
.parthead .big{font-size:34px;line-height:1}
#resumos .parthead{background:linear-gradient(110deg,#4f46e5,#6366f1 60%,#818cf8)}
#essencial .parthead{background:linear-gradient(110deg,#d97706,#f59e0b 60%,#fbbf24)}
#listas .parthead{background:linear-gradient(110deg,#0f766e,#0d9488 60%,#14b8a6)}
.topic{--tc:hsl(var(--h) 68% var(--Ls));--ts:hsl(var(--h) 85% var(--Lsoft));--tm:hsl(var(--h) 60% var(--Lmid));
background:var(--card);border:1px solid var(--line);border-left:6px solid var(--tc);border-radius:14px;padding:0 28px 18px;margin:20px 0;overflow:hidden}
.thead{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin:0 -28px 14px;padding:16px 28px;background:var(--ts);border-bottom:1px solid var(--tm)}
.thead h2{margin:0;font-size:21px;flex:1;min-width:200px;color:var(--tc)}
.chip{background:var(--tc);color:var(--card);font-weight:800;font-size:12.5px;padding:3px 11px;border-radius:999px;white-space:nowrap}
.golist{text-decoration:none;font-weight:700;font-size:13.5px;color:var(--tc);border:1.5px solid var(--tc);border-radius:999px;padding:4px 12px;white-space:nowrap}
.golist:hover{background:var(--tc);color:var(--card)}
.golist.none{border-style:dashed;opacity:.6}
.files{margin-bottom:8px;font-size:12.5px;color:var(--muted)}
.files span{margin-right:12px}
.prog-txt{font-weight:600;color:var(--ok)}
.md h3{font-size:17px;margin:22px 0 6px;color:var(--tc,inherit)}
.md strong{color:inherit}
.md table{border-collapse:collapse;margin:10px 0;font-size:14px;display:block;overflow-x:auto}
.md th,.md td{border:1px solid var(--line);padding:6px 10px;vertical-align:top;text-align:left}
.md th{background:var(--ts,var(--code));color:var(--tc,inherit)}
.md tr:nth-child(even) td{background:color-mix(in srgb,var(--code) 60%,transparent)}
.md code{background:var(--code);padding:1px 5px;border-radius:4px;font-size:.9em}
.md pre{background:#1e1b2e;color:#ece9ff;padding:12px 14px;border-radius:10px;overflow-x:auto;font-size:13.5px;line-height:1.45}
.md pre code{background:none;padding:0;color:inherit}
.md li{margin:3px 0}
.md li::marker{color:var(--tc,var(--muted))}
.md em{color:var(--muted)}
.md strong em,.md em strong{color:var(--fg)}
.md blockquote{margin:10px 0;padding:8px 14px;border-left:4px solid var(--tc,var(--line));background:var(--ts,var(--code));border-radius:0 8px 8px 0}
.fig{margin:16px 0;padding:14px 12px 10px;background:var(--ts,var(--code));border:1px solid var(--tm,var(--line));border-radius:12px;text-align:center;overflow-x:auto}
.fig svg{max-width:100%;height:auto;display:block;margin:0 auto}
.fig figcaption{font-size:13.5px;color:var(--muted);margin-top:8px;line-height:1.45}
.fig .n{fill:var(--card);stroke:var(--tc,#7c3aed);stroke-width:1.6}
.fig .n.hot{fill:var(--tc,#7c3aed)}.fig .n.hot+text,.fig .n.hot+text+text{fill:var(--card)}
.fig .n.s{stroke-dasharray:4 3}
.fig .n.dev{fill:hsl(10 75% var(--Lsoft));stroke:hsl(10 70% var(--Ls))}
.fig .n.tst{fill:hsl(215 80% var(--Lsoft));stroke:hsl(215 70% var(--Ls))}
.fig .e{stroke:var(--muted);stroke-width:1.5;fill:none}
.fig .e.vline{stroke-dasharray:5 5;opacity:.6}
.fig .ah{fill:var(--muted)}
.fig .t{fill:var(--fg);font:12.5px system-ui,sans-serif}.fig .t.b{font-weight:700;font-size:13.5px}
.fig .lb{fill:var(--tc,var(--muted));font:italic 700 11.5px system-ui,sans-serif}
.md h4{font-size:16px;margin:24px 0 6px;padding:6px 12px;border-radius:8px;background:var(--ts,var(--code));color:var(--tc,inherit);display:inline-block}
.md table.dt td:not(:first-child),.md table.dt th:not(:first-child){text-align:center;min-width:34px}
.md table.dt td:not(:first-child){font-weight:700;color:var(--tc,inherit)}
.fig .nd{cursor:help;outline:none}
.fig .nd:hover .n,.fig .nd:focus .n,.fig .nd.on .n{fill:var(--tc,#7c3aed);stroke-width:2.4}
.fig .nd:hover text,.fig .nd:focus text,.fig .nd.on text{fill:var(--card)}
#tip{position:fixed;z-index:30;max-width:340px;pointer-events:none;background:#1e1b2e;color:#ece9ff;border-radius:10px;padding:9px 12px;
font-size:13px;line-height:1.4;box-shadow:0 8px 24px #0005;opacity:0;transform:translateY(4px);transition:opacity .12s,transform .12s}
#tip.show{opacity:1;transform:none}
#tip b{display:block;margin-bottom:5px;color:#fff}
#tip pre{margin:0;font:12.5px ui-monospace,Menlo,monospace;white-space:pre;color:#c4f1c9}
.runbar{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;align-items:center;margin-top:10px;font-size:13.5px;color:var(--muted)}
.runbar button{border:1.5px solid var(--tc);background:var(--card);color:var(--tc);border-radius:999px;padding:4px 12px;font-weight:700;cursor:pointer;font-size:13px}
.runbar button:hover,.runbar button.on{background:var(--tc);color:var(--card)}
.runout{margin-top:8px;font-size:14px;min-height:1.5em}
.runout code{font-size:13px}
.fig .n.vis{fill:hsl(var(--h,260) 80% var(--Lmid))}
.fig .n.cur{fill:var(--tc);stroke-width:3}.fig .n.cur+text{fill:var(--card)}
.fig .e.vis{stroke:var(--tc);stroke-width:3}
.pager{display:flex;justify-content:space-between;gap:10px;margin-top:18px;padding-top:14px;border-top:1px dashed var(--line)}
.pg{text-decoration:none;font-size:13.5px;font-weight:600;padding:6px 14px;border-radius:999px;color:#fff;background:hsl(var(--h) 65% 48%)}
.pg:hover{filter:brightness(1.1)}
/* questões */
.q{border-top:1px solid var(--line);padding:16px 0 6px}
.q:first-of-type{border-top:none}
.qhead{display:flex;justify-content:space-between;align-items:center}
.qn{font-weight:800;background:var(--ts);color:var(--tc);padding:2px 12px;border-radius:999px;font-size:13px;border:1px solid var(--tm)}
.q.done-ok .qn{background:var(--ok-soft);color:var(--ok);border-color:var(--ok)}
.q.done-bad .qn{background:var(--bad-soft);color:var(--bad);border-color:var(--bad)}
.q.done-ok{box-shadow:inset 3px 0 0 var(--ok);padding-left:12px}
.q.done-bad{box-shadow:inset 3px 0 0 var(--bad);padding-left:12px}
.marks button{border:1px solid var(--line);background:var(--card);color:var(--muted);border-radius:8px;width:32px;height:28px;cursor:pointer;margin-left:4px;font-weight:700}
.mk.ok:hover{border-color:var(--ok);color:var(--ok)}.mk.bad:hover{border-color:var(--bad);color:var(--bad)}
.q.done-ok .mk.ok{background:var(--ok);color:#fff;border-color:var(--ok)}
.q.done-bad .mk.bad{background:var(--bad);color:#fff;border-color:var(--bad)}
ol.alts{list-style:none;padding-left:4px}
ol.alts li{margin:5px 0;padding:4px 10px;border-radius:8px;background:var(--code)}
.alt-l{font-weight:800;color:var(--tc);margin-right:4px}
ol.alts.parts li{background:none;padding:2px 4px;margin:3px 0}
.q[data-ans] ol.alts li{cursor:pointer;border:1.5px solid transparent;transition:.12s}
.q[data-ans]:not(.answered) ol.alts li:hover{border-color:var(--tc);background:var(--ts)}
.q.answered ol.alts li{cursor:default;opacity:.55}
.q.answered ol.alts li.right{opacity:1;border-color:var(--ok);background:var(--ok-soft)}
.q.answered ol.alts li.wrong{opacity:1;border-color:var(--bad);background:color-mix(in srgb,var(--bad) 14%,transparent)}
ol.alts li.right::after{content:" ✓ correta";font-weight:700;color:var(--ok);font-size:13px}
ol.alts li.wrong::after{content:" ✗ sua resposta";font-weight:700;color:var(--bad);font-size:13px}
.verdict{display:none;margin-top:10px;font-weight:800;padding:8px 14px;border-radius:10px}
.q.answered .verdict{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.verdict.ok{background:var(--ok-soft);color:var(--ok)}.verdict.bad{background:color-mix(in srgb,var(--bad) 14%,transparent);color:var(--bad)}
.verdict button{border:1px solid currentColor;background:transparent;color:inherit;border-radius:999px;padding:2px 10px;cursor:pointer;font-weight:600;font-size:12.5px}
details{margin:10px 0 6px}
summary{cursor:pointer;color:var(--tc);font-weight:700;font-size:14px;user-select:none;display:inline-block;padding:5px 14px;border:1.5px solid var(--tc);border-radius:999px}
summary:hover,details[open] summary{background:var(--tc);color:var(--card)}
.ans{margin-top:10px;background:var(--ok-soft);border-left:4px solid var(--ok);padding:10px 16px;border-radius:0 10px 10px 0}
.ans>*:first-child{margin-top:0}.ans>*:last-child{margin-bottom:0}
.toolbar{position:sticky;top:var(--top);z-index:5;background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(6px);padding:10px 0;display:flex;gap:8px;flex-wrap:wrap;align-items:center;border-bottom:1px solid var(--line)}
.toolbar button{border:1px solid var(--line);background:var(--card);color:var(--fg);border-radius:999px;padding:6px 14px;cursor:pointer;font-size:13.5px;font-weight:600}
.toolbar button:hover{border-color:var(--lis);color:var(--lis)}
.toolbar button.on{background:var(--bad);border-color:var(--bad);color:#fff}
.toolbar .score{color:var(--muted);font-size:13.5px;margin-left:auto}
.ess .thead .chip{font-size:14px;min-width:30px;text-align:center}
#totop{position:fixed;right:18px;bottom:18px;z-index:15;border:none;width:44px;height:44px;border-radius:50%;cursor:pointer;color:#fff;font-size:20px;
background:linear-gradient(135deg,#7c3aed,#db2777);box-shadow:0 6px 18px #7c3aed55;opacity:0;pointer-events:none;transition:.2s}
#totop.show{opacity:1;pointer-events:auto}
@media (max-width:1000px){.tabs a span{display:none}}
@media (max-width:900px){aside{transform:translateX(-100%);transition:.2s;z-index:18;box-shadow:0 0 30px #0005}
aside.open{transform:none} main{margin-left:0;padding:calc(var(--top) + 14px) 12px 100px} .topic{padding:0 16px 14px}.thead{margin:0 -16px 12px;padding:14px 16px}
#menu{display:block}.brand small,.pill{display:none}.tabs{margin-left:auto}.hub{grid-template-columns:1fr}}
@media print{.topbar,aside,#totop,.toolbar,.marks,.pager{display:none} main{margin:0;padding:0} details{display:block} details>summary{display:none} .topic{break-inside:avoid-page}}
</style>
</head>
<body>
<header class="topbar">
<button id="menu" aria-label="Abrir índice">☰</button>
<a class="brand" href="#top">Prova QoS<small>COS482 · prova 01/12</small></a>
<nav class="tabs">
<a href="#resumos" data-sec="resumos">📚 <span>Resumos</span></a>
<a href="#essencial" data-sec="essencial">⭐ <span>Essencial</span></a>
<a href="#listas" data-sec="listas">✏️ <span>Listas</span></a>
</nav>
<span class="pill" id="pill"></span>
</header>
<aside id="side">
<input class="search" id="search" type="search" placeholder="🔎 Buscar aula ou tema…" autocomplete="off">
<details class="grp g-res" open><summary>📚 Resumos por aula</summary>%%NAV_RES%%</details>
<details class="grp g-ess" open><summary>⭐ O essencial</summary>%%NAV_ESS%%</details>
<details class="grp g-lis" open><summary>✏️ Listas de exercícios</summary>%%NAV_LIS%%</details>
</aside>
<main id="top"><div class="wrap">
<div class="hero">
<h1>COS482 · Qualidade de Software</h1>
<p>Material de estudo para a prova teórica de 01/12. O conteúdo foi elaborado a partir dos slides e das listas de exercícios publicados no Moodle da disciplina; os PDFs originais não estão neste site.</p>
</div>
%%HUB%%

<section class="part" id="resumos">
<div class="parthead"><span class="big">📚</span><div><h1>1 · Resumo de cada aula</h1><p>Um resumo por conjunto de slides, na ordem do curso, focado no que as listas cobram.</p></div></div>
%%RESUMOS%%
</section>

<section class="part" id="essencial">
<div class="parthead"><span class="big">⭐</span><div><h1>2 · %%ESS_TITLE%%</h1><p>Para ler depois de já ter estudado as aulas.</p></div></div>
%%ESSENCIAL%%
</section>

<section class="part" id="listas">
<div class="parthead"><span class="big">✏️</span><div><h1>3 · Listas de exercícios</h1><p>%%TOTAL%% questões com resolução escondida. Nas de múltipla escolha, clique na alternativa: a resolução abre dizendo se você acertou, e a questão é marcada ✓ ou ✗ sozinha. Nas discursivas, responda, abra a resolução e marque ✓ (acertei) ou ✗ (revisar). As marcações ficam salvas neste navegador.</p></div></div>
<div class="toolbar">
<button onclick="toggleAll(true)">Abrir todas as resoluções</button>
<button onclick="toggleAll(false)">Fechar todas</button>
<button onclick="onlyBad()" id="fbad">Só as marcadas ✗</button>
<button onclick="resetMarks()">Limpar marcações</button>
<span class="score" id="score"></span>
</div>
%%LISTAS%%
</section>
</div></main>
<button id="totop" aria-label="Voltar ao topo" onclick="scrollTo({top:0})">↑</button>
<script>
const KEY='prova-qos-marks';
let marks={};try{marks=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
function save(){try{localStorage.setItem(KEY,JSON.stringify(marks))}catch(e){}}
const qs=[...document.querySelectorAll('.q')];
const side=document.getElementById('side');
function paint(){
  qs.forEach(q=>{const m=marks[q.dataset.q];q.classList.toggle('done-ok',m==='ok');q.classList.toggle('done-bad',m==='bad')});
  const v=Object.values(marks),ok=v.filter(x=>x==='ok').length,bad=v.filter(x=>x==='bad').length;
  document.getElementById('score').textContent=`✓ ${ok}  ·  ✗ ${bad}  ·  ${qs.length-ok-bad} sem marcação`;
  document.getElementById('pill').textContent=`✓ ${ok} · ✗ ${bad} de ${qs.length}`;
  document.querySelectorAll('article[data-lis]').forEach(art=>{
    const items=[...art.querySelectorAll('.q')],n=items.length,
      d=items.filter(q=>marks[q.dataset.q]).length,o=items.filter(q=>marks[q.dataset.q]==='ok').length;
    const link=side.querySelector(`a[data-lis="${art.dataset.lis}"]`);
    if(link){link.querySelector('.prog').textContent=`${d}/${n}`;link.querySelector('.bar i').style.width=(100*d/n)+'%'}
    art.querySelector('.prog-txt').textContent=d?`· ${d}/${n} feitas, ${o} certas`:'';
  });
}
qs.forEach(q=>q.querySelectorAll('.mk').forEach(b=>b.onclick=()=>{const v=b.classList.contains('ok')?'ok':'bad';
  if(marks[q.dataset.q]===v)delete marks[q.dataset.q];else marks[q.dataset.q]=v;
  save();paint()}));
function toggleAll(o){document.querySelectorAll('#listas details').forEach(d=>d.open=o)}
let filt=false;function onlyBad(){filt=!filt;qs.forEach(q=>q.style.display=filt&&marks[q.dataset.q]!=='bad'?'none':'');
  const b=document.getElementById('fbad');b.textContent=filt?'Mostrar todas':'Só as marcadas ✗';b.classList.toggle('on',filt)}
function resetMarks(){if(confirm('Apagar todas as marcações?')){marks={};picks={};save();savePicks();qs.forEach(q=>q.dataset.ans&&showPick(q,null));paint()}}
// clique na alternativa
const PKEY='prova-qos-picks';
let picks={};try{picks=JSON.parse(localStorage.getItem(PKEY)||'{}')}catch(e){}
function savePicks(){try{localStorage.setItem(PKEY,JSON.stringify(picks))}catch(e){}}
function showPick(q,l){
  const lis=q.querySelectorAll('ol.alts li'),v=q.querySelector('.verdict'),a=q.dataset.ans;
  lis.forEach(li=>li.classList.remove('right','wrong'));
  if(!l){q.classList.remove('answered');v.className='verdict';v.innerHTML='';return}
  q.classList.add('answered');
  lis.forEach(li=>{if(li.dataset.l===a)li.classList.add('right');else if(li.dataset.l===l)li.classList.add('wrong')});
  const ok=l===a;v.className='verdict '+(ok?'ok':'bad');
  v.innerHTML=(ok?`✅ Acertou! A resposta é (${a}).`:`❌ Errou: você marcou (${l}), a certa é (${a}).`)+' <button type="button">Tentar de novo</button>';
  v.querySelector('button').onclick=()=>{delete picks[q.dataset.q];savePicks();delete marks[q.dataset.q];save();showPick(q,null);q.querySelector('details').open=false;paint()};
}
qs.filter(q=>q.dataset.ans).forEach(q=>{
  if(picks[q.dataset.q])showPick(q,picks[q.dataset.q]);
  q.querySelectorAll('ol.alts li').forEach(li=>{
    const go=()=>{if(q.classList.contains('answered'))return;const l=li.dataset.l;
      picks[q.dataset.q]=l;savePicks();marks[q.dataset.q]=l===q.dataset.ans?'ok':'bad';save();
      showPick(q,l);q.querySelector('details').open=true;paint()};
    li.onclick=go;li.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();go()}};
  });
});
// menu no celular
document.getElementById('menu').onclick=()=>side.classList.toggle('open');
side.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>side.classList.remove('open')));
// busca no índice
const norm=s=>s.normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
document.getElementById('search').addEventListener('input',e=>{const t=norm(e.target.value.trim());
  side.querySelectorAll('.grp').forEach(g=>{let any=false;g.querySelectorAll('a').forEach(a=>{
    const hit=!t||norm(a.textContent+' '+(a.dataset.k||'')).includes(t);a.classList.toggle('nohit',!hit);any=any||hit});
    g.classList.toggle('nohit',!any);if(t)g.open=true})});
// destaca no índice e nas abas onde você está
const links=new Map([...side.querySelectorAll('a[href^="#"]')].map(a=>[a.getAttribute('href').slice(1),a]));
const tabs=[...document.querySelectorAll('.tabs a')];
const targets=[...document.querySelectorAll('.topic[id]')];
let current=null;
function spy(){
  const y=window.scrollY+document.documentElement.clientHeight*0.28;
  let best=null;for(const t of targets){if(t.offsetTop<=y)best=t;else break}
  if(best!==current){current&&links.get(current.id)?.classList.remove('on');current=best;
    const a=best&&links.get(best.id);if(a){a.classList.add('on');a.style.setProperty('--h',getComputedStyle(best).getPropertyValue('--h'));
      const r=a.getBoundingClientRect(),sr=side.getBoundingClientRect();if(r.top<sr.top+60||r.bottom>sr.bottom-20)a.scrollIntoView({block:'center'})}}
  const sec=best?best.closest('.part')?.id:null;tabs.forEach(t=>t.classList.toggle('on',t.dataset.sec===sec));
  document.getElementById('totop').classList.toggle('show',window.scrollY>600);
}
let tick=false;addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(()=>{spy();tick=false})}},{passive:true});
// dicas dos nós dos grafos (mouse, teclado e toque)
const tip=document.createElement('div');tip.id='tip';document.body.appendChild(tip);
let tipOn=null;
function showTip(el){tipOn&&tipOn.classList.remove('on');tipOn=el;el.classList.add('on');
  tip.innerHTML='';const b=document.createElement('b');b.textContent=el.dataset.tip;const pre=document.createElement('pre');pre.textContent=el.dataset.code;
  tip.append(b,pre);const r=el.getBoundingClientRect();tip.classList.add('show');
  const tw=tip.offsetWidth,th=tip.offsetHeight;let x=r.right+10,y=r.top+r.height/2-th/2;
  if(x+tw>innerWidth-8)x=r.left-tw-10;if(x<8)x=Math.max(8,r.left+r.width/2-tw/2),y=r.bottom+10;
  tip.style.left=x+'px';tip.style.top=Math.max(8,Math.min(y,innerHeight-th-8))+'px'}
function hideTip(){tip.classList.remove('show');tipOn&&tipOn.classList.remove('on');tipOn=null}
document.querySelectorAll('.nd[data-tip]').forEach(el=>{
  el.addEventListener('mouseenter',()=>showTip(el));el.addEventListener('mouseleave',hideTip);
  el.addEventListener('focus',()=>showTip(el));el.addEventListener('blur',hideTip);
  el.addEventListener('click',e=>{e.stopPropagation();tipOn===el?hideTip():showTip(el)})});
document.addEventListener('click',hideTip);addEventListener('scroll',hideTip,{passive:true});
// percorrer caminhos nos grafos de laço
const REQ={0:'não executa',1:'executa uma vez',2:'mais de uma vez (max − 1)',3:'max',4:'max + 1'};
document.querySelectorAll('.loopfig').forEach(fig=>{
  const paths=JSON.parse(fig.dataset.paths),out=fig.querySelector('.runout');let timer=null;
  fig.querySelectorAll('[data-run]').forEach(btn=>btn.addEventListener('click',()=>{
    clearInterval(timer);fig.querySelectorAll('.vis,.cur').forEach(e=>e.classList.remove('vis','cur'));
    fig.querySelectorAll('[data-run]').forEach(b=>b.classList.toggle('on',b===btn));
    const n=btn.dataset.run,seq=paths[n].split('-');let k=0;
    const voltas=seq.filter((x,i)=>x==='2'&&seq[i-1]==='3').length;
    const step=()=>{fig.querySelectorAll('.cur').forEach(e=>e.classList.remove('cur'));
      const c=fig.querySelector(`.n[data-n="${seq[k]}"]`);c.classList.add('vis','cur');
      if(k>0){const e=fig.querySelector(`[data-e="${seq[k-1]}-${seq[k]}"]`);e&&e.classList.add('vis')}
      out.innerHTML=`<b>n = ${n}</b> (${REQ[n]||''}): <code>${seq.slice(0,k+1).join('-')}</code>`+(k===seq.length-1?` · <b>${voltas} volta${voltas===1?'':'s'}</b> pela aresta 3→2`:'');
      if(++k>=seq.length)clearInterval(timer)};
    step();timer=setInterval(step,450)}))});
addEventListener('resize',()=>{current=null;spy()});
paint();spy();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    build()
