# -*- coding: utf-8 -*-
"""Gera o site estático da Max Concretos. Uso: python build.py"""
import json, pathlib
from html import escape as e
from content import CONFIG as C, PRODUTOS, SERVICOS, ETAPAS, FAQ

ROOT = pathlib.Path(__file__).parent
NAV = [("produtos", "Produtos"), ("servicos", "Serviços"), ("calculadora", "Calculadora"),
       ("guia-de-concretagem", "Guia de obra"), ("empresa", "A Max"), ("contato", "Contato")]

MARK = ('<svg class="mark" viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="24" fill="#c8102e"/>'
        '<path fill="none" stroke="#fff" stroke-width="5" d="M11 34V15l13 13 13-13v19"/></svg>')

# ---------- ilustrações originais (SVG) ----------
TRUCK = '''<svg class="truck" viewBox="0 0 640 360" role="img" aria-label="Caminhão betoneira da Max Concretos">
<g fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round">
<path class="draw" d="M40 262h560M66 262v-22h430v22"/>
<path class="draw" d="M470 240v-126h72l48 62v64z"/><path class="draw" d="M486 130h48l34 46h-82z"/>
<path class="draw" d="M96 240l22-34M330 240l-10-30M66 240l-26-62 30-10 34 62"/>
</g>
<g transform="rotate(-9 260 160)">
<clipPath id="drum"><path d="M92 160c20-44 70-82 150-82 70 0 126 32 162 62v40c-36 30-92 62-162 62-80 0-130-38-150-82z"/></clipPath>
<path fill="#c8102e" d="M92 160c20-44 70-82 150-82 70 0 126 32 162 62v40c-36 30-92 62-162 62-80 0-130-38-150-82z"/>
<g clip-path="url(#drum)"><g class="spin" fill="#0b1020">
<path d="M-40 60h34l74 200H34zM70 60h34l74 200h-34zM180 60h34l74 200h-34zM290 60h34l74 200h-34zM400 60h34l74 200h-34zM510 60h34l74 200h-34z"/></g></g>
<path fill="none" stroke="currentColor" stroke-width="3" d="M92 160c20-44 70-82 150-82 70 0 126 32 162 62v40c-36 30-92 62-162 62-80 0-130-38-150-82zM404 140l22 4v32l-22 4"/>
</g>
<g class="wheels">''' + "".join(
    f'<g class="wheel" style="transform-origin:{x}px 278px"><circle cx="{x}" cy="278" r="36" fill="#0b1020" stroke="currentColor" stroke-width="3"/><circle cx="{x}" cy="278" r="14" fill="none" stroke="currentColor" stroke-width="3"/><path d="M{x} 264v28M{x-14} 278h28" stroke="currentColor" stroke-width="3"/></g>'
    for x in (140, 222, 540)) + '''</g>
<g stroke="currentColor" stroke-width="1" fill="currentColor" font-family="Archivo,sans-serif" font-size="12">
<path d="M92 34h312M92 26v16M404 26v16" fill="none"/><text x="214" y="24" stroke="none">BALÃO EM ROTAÇÃO</text>
<path d="M40 336h560M40 328v16M600 328v16" fill="none"/><text x="270" y="354" stroke="none">MAX CONCRETOS</text></g></svg>'''

def _drum():
    import math
    def pt(a, r):
        return f"{300 + r*math.cos(math.radians(a)):.1f} {300 + r*math.sin(math.radians(a)):.1f}"
    blades = "".join(f'<path d="M{pt(a,70)} Q{pt(a+55,170)} {pt(a+70,250)} L{pt(a+98,250)} Q{pt(a+88,165)} {pt(a+40,70)}Z"/>' for a in range(0, 360, 60))
    return ('<svg class="drum" viewBox="0 0 600 600" role="img" aria-label="Balão de betoneira girando">'
            '<circle cx="300" cy="300" r="290" fill="#0b1020"/><circle cx="300" cy="300" r="252" fill="#c9c9c6"/>'
            f'<g class="turn" fill="#c8102e">{blades}</g>'
            '<circle cx="300" cy="300" r="74" fill="#c8102e"/><circle cx="300" cy="300" r="22" fill="#0b1020"/></svg>')

DRUM = _drum()

SLAB = '''<svg viewBox="0 0 560 320" class="slab" role="img" aria-label="Corte de um piso de concreto em camadas">
<defs><pattern id="soil" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0v14" stroke="#7b766b" stroke-width="3"/></pattern>
<pattern id="stone" width="34" height="26" patternUnits="userSpaceOnUse"><path d="M3 14l8-9 11 3 2 10-12 5zM23 4l7-3 4 8-7 3z" fill="#8d887c"/></pattern>
<pattern id="conc" width="40" height="40" patternUnits="userSpaceOnUse"><rect width="40" height="40" fill="#bcb8ae"/><circle cx="7" cy="9" r="3" fill="#77736a"/><circle cx="27" cy="22" r="4" fill="#8f8a80"/><circle cx="14" cy="32" r="2" fill="#6d6960"/><circle cx="34" cy="6" r="1.5" fill="#6d6960"/></pattern></defs>
<g class="layer l4"><rect x="20" y="236" width="380" height="64" fill="url(#soil)"/></g>
<g class="layer l3"><rect x="20" y="172" width="380" height="62" fill="url(#stone)" stroke="#0b1020"/></g>
<g class="layer l2"><rect x="20" y="70" width="380" height="100" fill="url(#conc)" stroke="#0b1020" stroke-width="2"/><path d="M28 132h364" stroke="#0b1020" stroke-width="3"/><g fill="#0b1020">''' + "".join(f'<circle cx="{x}" cy="132" r="6"/>' for x in range(50, 390, 48)) + '''</g></g>
<g class="layer l1"><rect x="20" y="54" width="380" height="14" fill="#c8102e" stroke="#0b1020"/></g>
<g font-family="Archivo,sans-serif" font-size="13" fill="#0b1020" stroke="#0b1020">
<path d="M400 61h30M400 110h30M400 203h30M400 268h30" fill="none"/>
<g stroke="none"><text x="436" y="65">CURA</text><text x="436" y="106">CONCRETO</text><text x="436" y="122">+ ARMADURA</text><text x="436" y="207">BASE</text><text x="436" y="272">SUBLEITO</text></g></g></svg>'''

def texture(n):
    """Amostra 'corpo de prova' desenhada: cada produto ganha uma composição própria."""
    import random
    r = random.Random(n)
    dots = "".join(f'<circle cx="{r.randint(0,320)}" cy="{r.randint(0,200)}" r="{r.choice([2,3,4,6,9,13])}" fill="{r.choice(["#6f6b62","#8d887d","#a7a298","#58554e","#d4d0c6"])}"/>' for _ in range(150))
    fib = "".join(f'<path d="M{r.randint(0,300)} {r.randint(0,190)}l{r.randint(-24,24)} {r.randint(-24,24)}" stroke="#0b1020" stroke-width="1.5"/>' for _ in range(40)) if "fibras" in n else ""
    base = {"colorido": "#a9573f", "leve": "#cbc7bd", "permeavel": "#8b867b"}.get(n, "#b4b0a6")
    return f'<svg class="tex" viewBox="0 0 320 200" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="320" height="200" fill="{base}"/>{dots}{fib}</svg>'

from fotos import foto, url as foto_url

def texture(n):
    return foto(n, 900, "tex")

TRUCK = foto("caminhao", 1200)

# ---------- layout ----------
def contato_item(k, rotulo):
    v = C.get(k)
    txt = e(v) if v else "<em>a definir</em>"
    if v and k == "telefone":
        txt = f'<a href="tel:+{C["whatsapp"]}">{e(v)}</a>'
    if v and k == "whatsapp":
        txt = f'<a href="https://wa.me/{v}" target="_blank" rel="noopener">{e(C["telefone"])}</a>'
    return f'<li><span>{rotulo}</span>{txt}</li>'

def layout(path, title, desc, body, cur=""):
    nav = "".join(f'<a href="/{s}"{" aria-current=page" if s == cur else ""}>{n}</a>' for s, n in NAV)
    url = C["site_url"].rstrip("/")
    canon = f'<link rel="canonical" href="{url}/{path}">' if url else ""
    cfg = json.dumps({"whatsapp": C["whatsapp"]})
    prods = "".join(f'<a href="/produtos/{p[0]}">{p[2]}</a>' for p in PRODUTOS[:6])
    doc = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#c8102e">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:locale" content="pt_BR">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Max Concretos">
<meta property="og:url" content="{url}/{path}">
<meta property="og:image" content="{url}/assets/og.jpg?v=1">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Max Concretos: concreto usinado e argamassa pronta">
<meta name="twitter:card" content="summary_large_image">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
{canon}
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<a class="skip" href="#conteudo">Ir para o conteúdo</a>
<div class="util"><span>Concreto usinado e argamassa pronta para construtoras e obras particulares</span><span>{f'<a href="tel:+{C["whatsapp"]}">{e(C["telefone"])}</a> · ' if C["telefone"] else ""}<a href="/contato">Atendimento</a></span></div>
<header class="top">
  <a class="brand" href="/">{MARK}<span><b>MAX</b>CONCRETOS</span></a>
  <button class="burger" aria-expanded="false" aria-controls="menu">Menu</button>
  <nav id="menu" aria-label="Principal">{nav}<a class="cta-nav" href="/orcamento">Pedir orçamento →</a></nav>
</header>
<main id="conteudo">
{body}
</main>
<footer class="foot">
  <div class="stripe"></div>
  <div class="wrap foot-grid">
    <div><a class="brand" href="/">{MARK}<span><b>MAX</b>CONCRETOS</span></a><p>Concreto usinado e argamassa pronta, do pedido à cura.</p></div>
    <div><h4>Produtos</h4>{prods}<a href="/produtos">Ver todos</a></div>
    <div><h4>Obra</h4><a href="/calculadora">Calculadora de volume</a><a href="/guia-de-concretagem">Guia de concretagem</a><a href="/servicos">Serviços</a><a href="/orcamento">Orçamento</a></div>
    <div><h4>Contato</h4><ul>{contato_item("telefone","Tel.")}{contato_item("horario","Horário")}</ul><a href="/privacidade">Privacidade</a></div>
  </div>
  <div class="wrap legal">© <span data-year>2026</span> Max Concretos · Imagens ilustrativas{" · CNPJ " + e(C["cnpj"]) if C["cnpj"] else ""}</div>
</footer>
<script>window.MAX={cfg}</script>
<script src="/assets/app.js" defer></script>
</body>
</html>
'''
    out = ROOT / (f"{path}.html" if path else "index.html")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding="utf-8")
    pages.append(path)

pages = []

# ---------- blocos ----------
def phead(tag, title, lead, bg="gruas"):
    return f'''<section class="phead" style="--bg:url('{foto_url(bg, 1600)}')"><div class="wrap"><p class="tag">{tag}</p><h1>{title}</h1><p class="lead">{lead}</p></div></section>'''

def cards(items):
    return '<div class="grid">' + "".join(
        f'<a class="pcard rv" data-fam="{p[1]}" href="/produtos/{p[0]}">{texture(p[0])}<div><p class="tag">{p[1]} · {p[4]}</p><h3>{p[2]}</h3><p>{p[3]}</p><span class="go">Ficha →</span></div></a>'
        for p in items) + '</div>'

def etapas():
    return '<ol class="steps">' + "".join(f'<li class="rv"><b>{i:02d}</b><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(ETAPAS, 1)) + '</ol>'

def faq(items):
    return '<div class="faq">' + "".join(f'<details class="rv"><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'

CALC = '''<form class="calc" data-calc>
  <fieldset><legend>O que você vai concretar?</legend>
    <label><input type="radio" name="forma" value="placa" checked> Laje ou piso</label>
    <label><input type="radio" name="forma" value="viga"> Viga ou baldrame</label>
    <label><input type="radio" name="forma" value="pilar"> Pilar redondo</label></fieldset>
  <div class="fields">
    <label data-f="placa viga">Comprimento (m)<input type="number" name="c" min="0" step="0.01" value="10" inputmode="decimal"></label>
    <label data-f="placa viga">Largura (m)<input type="number" name="l" min="0" step="0.01" value="5" inputmode="decimal"></label>
    <label data-f="placa">Espessura (cm)<input type="number" name="esp" min="0" step="0.5" value="10" inputmode="decimal"></label>
    <label data-f="viga">Altura (cm)<input type="number" name="alt" min="0" step="1" value="30" inputmode="decimal"></label>
    <label data-f="pilar">Diâmetro (cm)<input type="number" name="d" min="0" step="1" value="30" inputmode="decimal"></label>
    <label data-f="pilar">Altura do pilar (m)<input type="number" name="h" min="0" step="0.01" value="3" inputmode="decimal"></label>
    <label>Quantidade<input type="number" name="q" min="1" step="1" value="1" inputmode="numeric"></label>
    <label>Folga para perdas (%)<input type="number" name="perda" min="0" max="30" step="1" value="5" inputmode="numeric"></label>
  </div>
  <output class="result"><span>Volume a pedir</span><b data-vol>0,00</b><i>m³</i><small data-det></small>
  <a class="btn" data-pedir href="/orcamento">Pedir esse volume →</a></output>
</form>'''

SELETOR = '''<div class="picker" data-picker>
  <div class="opts" role="group" aria-label="Tipo de obra">
    <button type="button" data-k="casa" aria-pressed="true">Casa ou sobrado</button>
    <button type="button" data-k="alto" aria-pressed="false">Laje alta</button>
    <button type="button" data-k="galpao" aria-pressed="false">Galpão</button>
    <button type="button" data-k="externa" aria-pressed="false">Área externa</button>
    <button type="button" data-k="alvenaria" aria-pressed="false">Parede e piso</button>
  </div>
  <div class="answer" aria-live="polite"><p class="tag">Ponto de partida</p><h3></h3><p></p><a class="btn dark" href="#">Ver ficha →</a></div>
</div>
<p class="note">A especificação final é sempre a do projeto e do responsável técnico.</p>'''

CTA = '''<section class="cta" style="--bg:url(CTAFOTO)"><div class="wrap"><h2>Tem concretagem marcada?</h2>
<p>Mande volume, local e data. A proposta começa por aí.</p>
<a class="btn dark" href="/orcamento">Pedir orçamento →</a></div></section>'''

CTA = CTA.replace("CTAFOTO", "'" + foto_url("ceu", 1600) + "'")

# ---------- páginas ----------
marquee = "".join(f"<span>{w}</span>" for w in ["Fundação", "Laje", "Pilar", "Viga", "Contrapiso", "Piso industrial", "Muro de arrimo", "Calçada", "Reboco"] * 2)
serv = "".join(f'<li class="rv"><h3>{t}</h3><p>{d}</p></li>' for t, d in SERVICOS)

SEGMENTOS = [("residencial", "Residencial", "Casas, sobrados e edifícios.", "convencional"),
             ("industrial", "Industrial", "Galpões, pátios e pisos de alto tráfego.", "com-fibras"),
             ("comercial", "Comercial", "Lojas, escritórios e empreendimentos.", "bombeavel"),
             ("caminhao", "Infraestrutura", "Pavimentos, drenagem e obras urbanas.", "alto-desempenho")]
segs = "".join(f'<a class="seg rv" href="/produtos/{s}">{foto(k, 700)}<div><h3>{n}</h3><p>{d}</p></div></a>' for k, n, d, s in SEGMENTOS)
VALORES = [("Qualidade", "Material de acordo com a especificação do pedido e do projeto."),
           ("Pontualidade", "Programação combinada com o ritmo de quem está na obra."),
           ("Segurança", "Cuidado com as pessoas no canteiro e no trânsito."),
           ("Responsabilidade", "Atenção ao desperdício, à água e ao destino das sobras.")]
valores = "".join(f'<li class="rv"><h3>{n}</h3><p>{d}</p></li>' for n, d in VALORES)

home = f'''
<section class="hero">
  {foto("hero", 2000, "hero-bg", True)}
  <div class="wrap">
    <h1>Concreto que sustenta grandes e pequenas obras</h1>
    <p class="lead">Concreto usinado e argamassa pronta, dosados conforme o projeto e programados para a sua equipe.</p>
    <div class="row"><a class="btn" href="/orcamento">Pedir orçamento</a><a class="btn line" href="/empresa">Conheça a Max</a></div>
  </div>
</section>
<nav class="quick" aria-label="Acesso rápido"><div class="wrap">
  <a href="/produtos"><b>Produtos</b><span>Concretos e argamassas</span></a>
  <a href="/calculadora"><b>Calculadora</b><span>Volume para a sua peça</span></a>
  <a href="/guia-de-concretagem"><b>Guia de obra</b><span>Do preparo à cura</span></a>
  <a href="/orcamento"><b>Orçamento</b><span>Conte sobre a obra</span></a>
</div></nav>
<section class="sec"><div class="wrap split">
  <div><p class="tag">A Max Concretos</p><h2>Compromisso com a hora marcada</h2>
  <p class="big">Quando o caminhão sai, a obra inteira está esperando. Por isso cada pedido começa por entender o projeto, o acesso e o prazo.</p>
  <ul class="checks"><li>Especificação registrada no pedido</li><li>Orientação sobre bombeamento e recebimento</li><li>Informação clara sobre data e horário</li></ul>
  <a class="btn" href="/empresa">Sobre a empresa</a></div>
  <div class="duo rv">{foto("planos", 900)}{foto("equipe", 900)}</div>
</div></section>
<section class="sec alt"><div class="wrap">
  <header class="h"><p class="tag">Onde atuamos</p><h2>Soluções por tipo de obra</h2></header>
  <div class="segs">{segs}</div>
</div></section>
<section class="sec"><div class="wrap">
  <header class="h"><p class="tag">Produtos</p><h2>Concretos e argamassas</h2><a href="/produtos">Ver catálogo completo</a></header>
  {cards([PRODUTOS[0], PRODUTOS[1], PRODUTOS[3], PRODUTOS[8], PRODUTOS[9], PRODUTOS[10]])}
</div></section>
<section class="sec ink"><div class="wrap">
  <header class="h"><p class="tag">Do pedido à cura</p><h2>Como trabalhamos</h2></header>
  {etapas()}
</div></section>
<section class="sec"><div class="wrap">
  <header class="h"><p class="tag">Nossos compromissos</p><h2>O que orienta cada entrega</h2></header>
  <ul class="valores">{valores}</ul>
</div></section>
<section class="sec alt"><div class="wrap">
  <header class="h"><p class="tag">Ferramenta</p><h2>Calcule o volume de concreto</h2></header>
  {CALC}
</div></section>
<section class="sec"><div class="wrap split top-al">
  <div><p class="tag">Serviços</p><h2>Junto com o material</h2><ul class="list">{serv}</ul></div>
  <div><p class="tag">Dúvidas comuns</p><h2>Antes de pedir</h2>{faq(FAQ[:4])}<a href="/guia-de-concretagem#duvidas">Todas as dúvidas</a></div>
</div></section>
{CTA}'''
layout("", "Max Concretos | Concreto usinado e argamassa pronta", "Concreto usinado, bombeável e argamassa pronta para a sua obra. Calcule o volume e peça orçamento à Max Concretos.", home)

layout("produtos", "Produtos | Max Concretos", "Tipos de concreto usinado e argamassa pronta da Max Concretos.",
  phead("Catálogo", "Produtos", "Escolha a família ou abra a ficha de cada material.") +
  '<section class="sec"><div class="wrap"><div class="opts filter" data-filter role="group" aria-label="Filtrar"><button aria-pressed="true" data-v="">Todos</button><button aria-pressed="false" data-v="Concreto">Concreto</button><button aria-pressed="false" data-v="Argamassa">Argamassa</button></div>' +
  cards(PRODUTOS) + '</div></section>' + CTA, "produtos")

for p in PRODUTOS:
    slug, fam, nome, cham, res, slump, usos, cuid, txt = p
    rel = [x for x in PRODUTOS if x[1] == fam and x[0] != slug][:3]
    body = (phead(f'<a href="/produtos">Produtos</a> / {fam}', nome, cham, slug) + f'''
<section class="sec"><div class="wrap split top-al">
  <article>{"".join(f"<p class='big'>{t}</p>" for t in txt)}
    <div class="two-col"><div><h3>Onde usar</h3><ul class="bul">{"".join(f"<li>{u}</li>" for u in usos)}</ul></div>
    <div><h3>Cuidados na obra</h3><ul class="bul">{"".join(f"<li>{u}</li>" for u in cuid)}</ul></div></div>
  </article>
  <aside class="sheet">{texture(slug)}<dl><dt>Família</dt><dd>{fam}</dd><dt>Resistência</dt><dd>{res}</dd><dt>Consistência</dt><dd>{slump}</dd></dl>
  <p class="note">Valores de referência. Vale o especificado em projeto.</p><a class="btn" href="/orcamento?produto={slug}">Orçar este produto →</a></aside>
</div></section>
<section class="sec alt"><div class="wrap"><header class="h"><h2>Veja também</h2></header>{cards(rel)}</div></section>''' + CTA)
    layout(f"produtos/{slug}", f"{nome} | Max Concretos", f"{nome}: {cham}", body, "produtos")

layout("servicos", "Serviços | Max Concretos", "Bombeamento, programação de concretagem e orientação no pedido.",
  phead("Serviços", "Mais que a entrega", "O que ajuda a concretagem a terminar bem.", "caminhao") +
  '<section class="sec"><div class="wrap"><ul class="list wide">' + serv + '''</ul></div></section>
<section class="sec alt"><div class="wrap"><header class="h"><h2>Que bomba pedir?</h2></header>
<div class="tablewrap"><table><tr><th>Situação</th><th>Equipamento usual</th><th>Informe no pedido</th></tr>
<tr><td>Laje de sobrado ou edifício baixo</td><td>Bomba lança</td><td>Altura, recuo e fiação na rua</td></tr>
<tr><td>Edifício alto ou longa distância</td><td>Bomba estacionária</td><td>Altura, percurso da tubulação</td></tr>
<tr><td>Térreo com acesso direto</td><td>Descarga pela bica</td><td>Largura e inclinação do acesso</td></tr></table></div></div></section>''' + CTA, "servicos")

layout("calculadora", "Calculadora de volume de concreto | Max Concretos", "Calcule quantos metros cúbicos de concreto pedir para laje, viga, baldrame ou pilar.",
  phead("Ferramenta", "Calculadora de volume", "Preencha as medidas e veja quanto pedir.") + f'<section class="sec"><div class="wrap">{CALC}<p class="note">Estimativa. Confira com o projeto antes de fechar o pedido.</p></div></section>' + CTA, "calculadora")

check = ["Fôrmas travadas, limpas e estanques", "Armadura conferida pelo responsável técnico", "Eletrodutos e tubulações já posicionados",
         "Acesso livre para o caminhão", "Equipe, vibrador e ferramentas prontos", "Lona e água para proteção e cura"]
layout("guia-de-concretagem", "Guia de concretagem | Max Concretos", "Do preparo das fôrmas à cura: o que fazer antes, durante e depois de concretar.",
  phead("Guia de obra", "Concretagem sem susto", "O que resolver antes, durante e depois.", "equipe") + f'''
<section class="sec"><div class="wrap split"><div><h2>Antes do caminhão chegar</h2><p>Marque o que já está pronto. A lista fica salva neste navegador.</p>
<ul class="check" data-check>{"".join(f'<li><label><input type="checkbox"> <span>{c}</span></label></li>' for c in check)}</ul></div><div class="rv">{SLAB}</div></div></section>
<section class="sec ink"><div class="wrap"><header class="h"><h2>Passo a passo</h2></header>{etapas()}</div></section>
<section class="sec" id="duvidas"><div class="wrap narrow"><header class="h"><h2>Dúvidas frequentes</h2></header>{faq(FAQ)}</div></section>''' + CTA, "guia-de-concretagem")

layout("empresa", "A Max Concretos", "Conheça o jeito de trabalhar da Max Concretos.",
  phead("A Max", "Concreto é compromisso com hora marcada", "Quando o caminhão sai, a obra inteira está esperando. O nosso trabalho é organizado em torno disso.") + f'''
<section class="sec"><div class="wrap split"><div><h2>Como queremos trabalhar</h2>
<p class="big">Pedido bem entendido antes de carregar. Informação clara sobre horário. Material de acordo com o que foi especificado.</p></div><div class="duo rv">{foto("vistoria", 900)}{foto("caminhao", 900)}</div></div></section>
<section class="sec alt"><div class="wrap"><ul class="list wide">
<li class="rv"><h3>Clareza</h3><p>O que foi combinado está por escrito: especificação, volume, data e condições.</p></li>
<li class="rv"><h3>Ritmo</h3><p>A programação considera a sua equipe, não só a nossa rota.</p></li>
<li class="rv"><h3>Cuidado</h3><p>Segurança no canteiro e no trânsito não é negociável.</p></li></ul></div></section>''' + CTA, "empresa")

opts = "".join(f'<option value="{p[0]}">{p[2]}</option>' for p in PRODUTOS)
FORM = f'''<form class="form" data-form>
<label>Nome<input name="Nome" required autocomplete="name"></label>
<label>Telefone<input name="Telefone" type="tel" required autocomplete="tel"></label>
<label>Cidade e bairro da obra<input name="Local" required></label>
<label>Produto<select name="Produto"><option value="">Ainda não sei</option>{opts}</select></label>
<label>Volume estimado (m³)<input name="Volume" type="number" min="0" step="0.5" inputmode="decimal"></label>
<label>Data desejada<input name="Data" type="date"></label>
<label>Precisa de bomba?<select name="Bomba"><option>Não sei</option><option>Sim</option><option>Não</option></select></label>
<label class="full">Detalhes<textarea name="Detalhes" rows="4" placeholder="Resistência do projeto, acesso, andar..."></textarea></label>
<button class="btn full" type="submit">Montar pedido →</button>
<div class="full sent" hidden role="status"><p></p><textarea rows="9" readonly></textarea><button type="button" class="btn line" data-copy>Copiar pedido</button></div>
</form>'''
layout("orcamento", "Pedir orçamento | Max Concretos", "Peça orçamento de concreto usinado ou argamassa pronta.",
  phead("Orçamento", "Conte sobre a sua obra", "Quanto mais completo, mais certeira é a proposta.") + f'<section class="sec"><div class="wrap narrow">{FORM}</div></section>', "orcamento")

layout("contato", "Contato | Max Concretos", "Fale com a Max Concretos.",
  phead("Contato", "Fale com a gente", "Para orçamento, use o formulário: ele já leva as informações da obra.", "vistoria") + f'''
<section class="sec"><div class="wrap split top-al"><ul class="contact">{contato_item("telefone","Telefone")}{contato_item("whatsapp","WhatsApp")}{contato_item("horario","Horário")}{contato_item("regiao","Região atendida")}</ul>
<div><h2>Orçamento</h2><p>Informe local, volume e data em um único pedido.</p><a class="btn" href="/orcamento">Abrir formulário →</a></div></div></section>''', "contato")

layout("privacidade", "Privacidade | Max Concretos", "Como o site da Max Concretos trata seus dados.",
  phead("Legal", "Privacidade", "O que acontece com o que você digita aqui.") + '''
<section class="sec"><div class="wrap narrow"><h3>Formulário de orçamento</h3><p>Os dados são usados no seu navegador para montar a mensagem do pedido. Este site não grava o formulário em servidor. O envio só acontece quando você confirma no WhatsApp.</p>
<h3>Armazenamento local</h3><p>A lista de preparo do guia fica salva apenas no seu navegador.</p>
<h3>Conteúdo externo</h3><p>As fontes são carregadas do Google Fonts e as fotos do Unsplash. Esses serviços recebem o endereço IP do visitante.</p>
<h3>Seus direitos</h3><p>Pela LGPD, você pode pedir acesso, correção ou exclusão dos dados enviados, pelos canais de contato.</p></div></section>''')

layout("404", "Página não encontrada | Max Concretos", "Página não encontrada.",
  phead("Erro 404", "Essa peça não foi concretada", "A página que você procura não existe.") + '<section class="sec"><div class="wrap"><a class="btn" href="/">Voltar ao início</a></div></section>')

url = C["site_url"].rstrip("/")
if url:
    locs = "".join(f"<url><loc>{url}/{p}</loc></url>" for p in pages if p != "404")
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{locs}</urlset>', encoding="utf-8")
(ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\n" + (f"Sitemap: {url}/sitemap.xml\n" if url else ""), encoding="utf-8")
print(len(pages), "páginas geradas")
