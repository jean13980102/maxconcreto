# -*- coding: utf-8 -*-
"""Gera a imagem de compartilhamento (assets/og.jpg) e o ícone de atalho.
Uso: python tools/og.py   (requer Pillow e as fontes Segoe UI do Windows)"""
import pathlib, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from content import CONFIG as C

S = 2  # desenha em dobro e reduz, para as bordas ficarem suaves
RED, INK, WHITE, GRAY = "#c8102e", "#15171c", "#ffffff", "#c9cbd1"

img = Image.new("RGB", (1200 * S, 630 * S), INK)
d = ImageDraw.Draw(img)

def p(*v):
    return [x * S for x in v]

def font(nome, tam):
    return ImageFont.truetype(f"C:/Windows/Fonts/{nome}", tam * S)

def texto(x, y, t, f, cor=WHITE):
    d.text((x * S, y * S), t, font=f, fill=cor)

def poli(pontos, cor):
    d.polygon([(x * S, y * S) for x, y in pontos], fill=cor)

def disco(x, y, r, cor):
    d.ellipse(p(x - r, y - r, x + r, y + r), fill=cor)

def marca(img_d, x, y, r, esc):
    img_d.ellipse([(x - r) * esc, (y - r) * esc, (x + r) * esc, (y + r) * esc], fill=RED)
    k = r / 24
    pts = [(x + (a - 24) * k, y + (b - 24) * k) for a, b in ((11, 34), (11, 15), (24, 28), (37, 15), (37, 34))]
    img_d.line([(a * esc, b * esc) for a, b in pts], fill=WHITE, width=int(5 * k * esc), joint="curve")

# painel vermelho inclinado
poli([(770, 0), (1200, 0), (1200, 630), (660, 630)], RED)

# caminhão betoneira
d.rounded_rectangle(p(772, 392, 1150, 420), radius=6 * S, fill=INK)          # chassi
poli([(1046, 392), (1046, 262), (1108, 262), (1150, 326), (1150, 392)], WHITE)  # cabine
poli([(1062, 278), (1102, 278), (1130, 322), (1062, 322)], INK)              # janela
balao = [(800, 318), (822, 266), (872, 232), (944, 228), (1000, 262), (1028, 296),
         (1028, 322), (990, 356), (912, 384), (842, 374)]
mascara = Image.new("L", img.size, 0)
ImageDraw.Draw(mascara).polygon([(x * S, y * S) for x, y in balao], fill=255)
listras = Image.new("RGB", img.size, WHITE)
dl = ImageDraw.Draw(listras)
for x in range(760, 1100, 66):
    dl.polygon([(v * S, w * S) for v, w in ((x, 200), (x + 26, 200), (x + 106, 400), (x + 80, 400))], fill=INK)
img.paste(listras, (0, 0), mascara)
d = ImageDraw.Draw(img)
poli([(800, 392), (778, 322), (806, 312), (842, 392)], WHITE)                # calha
for x in (832, 908, 1092):
    disco(x, 430, 40, INK); disco(x, 430, 34, "#2b2e36"); disco(x, 430, 14, WHITE)
d.line(p(720, 472, 1168, 472), fill=WHITE, width=3 * S)

# marca e textos
marca(d, 112, 108, 40, S)
texto(170, 68, "MAX", font("seguibl.ttf", 50))
texto(302, 86, "CONCRETOS", font("segoeui.ttf", 32), GRAY)
grande = font("seguibl.ttf", 72)
for i, linha in enumerate(("Concreto usinado", "e argamassa", "pronta")):
    texto(68, 182 + i * 82, linha, grande)
d.rectangle(p(72, 452, 152, 459), fill=RED)
texto(72, 482, "Peça seu orçamento", font("segoeui.ttf", 30), GRAY)
if C["telefone"]:
    texto(72, 520, C["telefone"], font("seguibl.ttf", 46))
site = C["site_url"].split("//")[-1]
if site:
    f = font("segoeuib.ttf", 26)
    texto(1152 - d.textlength(site, font=f) / S, 560, site, f)

img.resize((1200, 630), Image.LANCZOS).save(ROOT / "assets" / "og.jpg", quality=88, optimize=True)

ico = Image.new("RGB", (720, 720), WHITE)
marca(ImageDraw.Draw(ico), 90, 90, 80, 4)
ico.resize((180, 180), Image.LANCZOS).save(ROOT / "assets" / "apple-touch-icon.png")
print("assets/og.jpg", (ROOT / "assets" / "og.jpg").stat().st_size // 1024, "KB")
