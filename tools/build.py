# -*- coding: utf-8 -*-
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import pages_a, pages_b
from pages_a import ARTICLES
pages_a.home(); pages_b.servicios(); pages_b.emdata(); pages_b.nosotros(); pages_b.blog(); pages_b.contacto(); pages_b.portafolio(); pages_b.notfound()
for a in ARTICLES: pages_b.article(a)
import legal_texts; legal_texts.build()

# ---- sitemap / robots / llms / manifest / vercel
urls=["/","/servicios/","/emdata/","/nosotros/","/portafolio/","/blog/","/contacto/"]+["/blog/%s/"%a['slug'] for a in ARTICLES]+["/politica-de-privacidad/","/terminos-y-condiciones/","/politica-de-cookies/"]
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f'<url><loc>{CFG["DOMAIN"]}{u}</loc><lastmod>2026-11-27</lastmod><changefreq>monthly</changefreq><priority>{"1.0" if u=="/" else "0.8"}</priority></url>\n' for u in urls)+'</urlset>\n'
open(os.path.join(ROOT,'sitemap.xml'),'w').write(sm)
open(os.path.join(ROOT,'robots.txt'),'w').write(f"User-agent: *\nAllow: /\n\n# Rastreadores de IA permitidos (GEO)\nUser-agent: GPTBot\nAllow: /\nUser-agent: ClaudeBot\nAllow: /\nUser-agent: PerplexityBot\nAllow: /\nUser-agent: Google-Extended\nAllow: /\n\nSitemap: {CFG['DOMAIN']}/sitemap.xml\n")
open(os.path.join(ROOT,'llms.txt'),'w').write(f"""# emdecob
> emdecob (agilidad corporativa BPS) es una empresa de {CFG['CITY']}, {CFG['REGION']} (Colombia) que ofrece Contact Center Multicanal, Gestión Integral de Cobro (que incluye la gestión de cartera en propiedad horizontal), Servicios Jurídicos Integrales (con JURICOB, su plataforma propia de seguimiento judicial) y Transformación Digital y Analítica de Datos (EMDATA). Lema: operar con convicción, medir con honestidad.

## Páginas principales
- [Inicio]({CFG['DOMAIN']}/): visión general y servicios.
- [Servicios]({CFG['DOMAIN']}/servicios/): Contact Center Multicanal, Gestión Integral de Cobro, Servicios Jurídicos Integrales, Transformación Digital y Analítica de Datos.
- [EMDATA]({CFG['DOMAIN']}/emdata/): tableros de inteligencia empresarial (Power BI) para ventas, logística, contabilidad, marketing y cartera.
- [Nosotros]({CFG['DOMAIN']}/nosotros/): manifiesto, identidad, método y equipo.
- [Portafolio]({CFG['DOMAIN']}/portafolio/): casos con resultados.
- [Blog]({CFG['DOMAIN']}/blog/): artículos sobre cobranza, datos y respaldo jurídico.
- [Contacto]({CFG['DOMAIN']}/contacto/): formulario comercial, solicitud de demo de JURICOB y talento.

## Datos clave
- Ubicación: {CFG['CITY']}, {CFG['REGION']}, Colombia. Cobertura: Colombia.
- Servicios: Contact Center Multicanal, Gestión Integral de Cobro (con gestión de cartera en propiedad horizontal), Servicios Jurídicos Integrales (con JURICOB) y Transformación Digital y Analítica de Datos (EMDATA).
- JURICOB: plataforma propia de seguimiento judicial ({CFG['JURICOB']}).
""")
json.dump({"name":"emdecob","short_name":"emdecob","start_url":"/","display":"standalone","background_color":"#F5F5F5","theme_color":"#01633A","icons":[{"src":"/assets/icons/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"/assets/icons/icon-512.png","sizes":"512x512","type":"image/png"}]},open(os.path.join(ROOT,'site.webmanifest'),'w'),ensure_ascii=False,indent=2)
json.dump({"cleanUrls":True,"trailingSlash":True,"headers":[
  {"source":"/assets/(.*)","headers":[{"key":"Cache-Control","value":"public, max-age=31536000, immutable"}]},
  {"source":"/(.*)","headers":[{"key":"X-Content-Type-Options","value":"nosniff"},{"key":"Referrer-Policy","value":"strict-origin-when-cross-origin"},{"key":"X-Frame-Options","value":"SAMEORIGIN"}]}],
  "redirects":[
   {"source":"/contact-center-armenia","destination":"/servicios/#contact-center","permanent":True},
   {"source":"/recuperacion-de-cartera-armenia","destination":"/servicios/#gestion-integral-de-cobro","permanent":True},
   {"source":"/propiedad-horizontal-armenia","destination":"/servicios/#gestion-cartera-propiedad-horizontal","permanent":True},
   {"source":"/blog/pro-y-contras-recuperacion-cartera-propiedad-horizontal","destination":"/blog/gestion-cartera-propiedad-horizontal-sostenibilidad-financiera/","permanent":True},
   {"source":"/blog/resolucion-de-conflictos-colombia","destination":"/blog/aliado-especializado-procesos-judiciales-masivos/","permanent":True},
   {"source":"/servicios-juridicos-armenia","destination":"/servicios/#servicios-juridicos-integrales","permanent":True},
   {"source":"/inteligencia-empresarial-power-bi-armenia","destination":"/servicios/#transformacion-digital","permanent":True},
   {"source":"/unete-a-nuestro-equipo","destination":"/contacto/?tab=talento","permanent":True},
   {"source":"/inicio","destination":"/","permanent":True}]},open(os.path.join(ROOT,'vercel.json'),'w'),indent=2,ensure_ascii=False)
print("build ok:",len(urls),"urls")

import build_local
