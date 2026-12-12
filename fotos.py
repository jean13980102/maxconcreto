# -*- coding: utf-8 -*-
"""Fotos do site (Unsplash, licença gratuita). São ilustrativas.
Para usar uma foto própria: salve em assets/fotos/<chave>.jpg e rode python build.py."""
import pathlib
from html import escape

FOTOS = {
 "hero": ("photo-1774931363306-5a896cd4dd02", "Equipe lançando concreto em uma obra"),
 "equipe": ("photo-1541888946425-d81bb19240f5", "Trabalhadores sobre uma laje em execução"),
 "planos": ("photo-1778074762022-c33cc42f79ae", "Profissionais conferindo o projeto na obra"),
 "vistoria": ("photo-1759272548449-7b689a81c8fb", "Dois profissionais de capacete no canteiro"),
 "gruas": ("photo-1429497419816-9ca5cfb4571a", "Guindastes sobre um edifício em construção"),
 "caminhao": ("photo-1784644579477-3fa2b0af8ac2", "Canteiro de obras com caminhão betoneira"),
 "ceu": ("photo-1485083269755-a7b559a4fe5e", "Guindastes sobre a cidade"),
 "residencial": ("photo-1576577610667-c9ea0ac983fd", "Edifício residencial em construção"),
 "industrial": ("photo-1772305336606-989a457ffbae", "Galpão com piso de concreto polido"),
 "comercial": ("photo-1594585098652-21c58491eb0e", "Edifícios comerciais"),
 "convencional": ("photo-1673978484328-40359db01843", "Equipe concretando sobre armadura"),
 "bombeavel": ("photo-1694521787162-5373b598945c", "Concretagem em andamento vista de cima"),
 "alto-desempenho": ("photo-1576577610667-c9ea0ac983fd", "Estrutura de edifício alto"),
 "autoadensavel": ("photo-1653280693244-d72876d5e422", "Montagem de fôrmas e armaduras"),
 "com-fibras": ("photo-1772305595483-6b058aff40f9", "Acabamento de um piso industrial"),
 "leve": ("photo-1531834685032-c34bf0d84c77", "Estrutura em construção com equipe"),
 "permeavel": ("photo-1727200446200-c9ee44dc6bb2", "Textura de superfície de cimento"),
 "colorido": ("photo-1783554467905-edd4c1b08321", "Piso de concreto com acabamento reflexivo"),
 "argamassa-estabilizada": ("photo-1704005446360-5f30e4276182", "Assentamento de tijolos com argamassa"),
 "contrapiso": ("photo-1759542878135-bc80368e74ef", "Trabalhadores executando um piso"),
 "reboco": ("photo-1768839725085-829e6ac7ac26", "Mãos aplicando massa na parede"),
 "assentamento": ("photo-1701850009190-2859ba2aeea6", "Argamassa sendo aplicada em blocos"),
}
ROOT = pathlib.Path(__file__).parent

def url(k, w=900):
    if (ROOT / "assets" / "fotos" / f"{k}.jpg").exists():
        return f"/assets/fotos/{k}.jpg"
    return f"https://images.unsplash.com/{FOTOS[k][0]}?auto=format&fit=crop&w={w}&q=70"

def foto(k, w=900, cls="ph", eager=False):
    carga = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img class="{cls}" src="{url(k, w)}" srcset="{url(k, w//2)} {w//2}w, {url(k, w)} {w}w" '
            f'sizes="(max-width:760px) 100vw, {min(w, 800)}px" alt="{escape(FOTOS[k][1])}" {carga}>')
