import json
# -*- coding: utf-8 -*-
from common import *

def r(i=0): return ' reveal" style="--d:%.2fs'%(i*0.08)   # helper: class="... reveal" style="--d:..."

# ============================ INICIO ============================
def home():
    ld = org_ld()+[{"@context":"https://schema.org","@type":"WebPage","name":"emdecob · agilidad corporativa BPS","url":CFG['DOMAIN']+"/","inLanguage":"es-CO","about":{"@id":CFG['DOMAIN']+"/#organization"}}]
    h = head("/", "emdecob | Contact Center Multicanal, Gestión Integral de Cobro, Jurídico y Datos en Armenia, Quindío",
        "emdecob ofrece Contact Center Multicanal, Gestión Integral de Cobro, Servicios Jurídicos Integrales y Transformación Digital y Analítica de Datos (EMDATA). Operamos con convicción y medimos con honestidad desde Armenia, Quindío.", ld, og="foto-equipo-colaborando-aereo")
    h += header('inicio')
    PHS=(PH_SUB[0],PH_SUB[1],'','foto-torre-corporativa','',[],'sostenibilidad financiera y sana convivencia')
    HSVC=list(SVC[:2])+[PHS]+list(SVC[2:])
    def _num(s):
        k=[x[0] for x in SVC].index(s[0])+1 if s[0]!=PHS[0] else None
        return '2.1' if k is None else '0%d'%k
    names=[s[1] for s in HSVC]
    caps=[s[6] for s in HSVC]
    slides="".join(f'''<div class="hs" aria-hidden="true">{img(s[3],'Servicio de '+s[1]+' de emdecob',cls="",lazy=(i>0))}<div class="cap"><b>{s[1]}</b><span>{caps[i]}</span></div></div>''' for i,s in enumerate(HSVC))
    items="".join(f'<li><button type="button" aria-label="Ver {s[1]}"><span class="n">{_num(s)}</span>{s[1]}<span class="bar"></span></button></li>' for i,s in enumerate(HSVC))
    h += f'''
<section class="hero-home" aria-label="Presentación">
  <img class="hex-deco d1" src="/assets/img/isotipo-emdecob.png" alt="" aria-hidden="true">
  <img class="hex-deco d2" src="/assets/img/isotipo-emdecob.png" alt="" aria-hidden="true">
  <div class="wrap hero-grid">
    <div>
      <span class="eyebrow">agilidad corporativa bps</span>
      <h1><span class="line"><span>Operar con convicción.</span></span><span class="line"><span>Medir con honestidad.</span></span></h1>
      <p class="lead">Somos personas que escuchan, cobran con respeto, cuidan lo jurídico y vuelven los datos fáciles de entender. Un equipo, un proceso y una métrica compartida para que usted decida con contexto.</p>
      <div class="hero-actions"><a class="btn btn-primary" href="{wa_url()}" {WA_ATTR}>hablemos <span class="arr" aria-hidden="true">→</span></a><a class="btn btn-ghost" href="/portafolio/">portafolio <span class="arr" aria-hidden="true">→</span></a></div>
      <ul class="svc-list" aria-label="Nuestros servicios">{items}</ul>
    </div>
    <div class="hero-stage" aria-label="Galería animada de servicios">
      <svg class="hero-hexlines" viewBox="0 0 100 100" aria-hidden="true"><polygon pathLength="1" points="50,2 96,26 96,74 50,98 4,74 4,26"/><polygon pathLength="1" points="50,8 90,30 90,70 50,92 10,70 10,30"/><polygon pathLength="1" points="50,14 84,34 84,66 50,86 16,66 16,34"/></svg>
      {slides}
      <div class="chip c1"><i></i>operación conectada</div>
      <div class="chip c2"><i></i>datos en tiempo real</div>
    </div>
  </div>
</section>

<section class="section" style="padding-top:20px"><div class="wrap"><div class="stats">
  <div class="stat reveal"><b data-count="17" data-dec="0">17</b><span>años de experiencia con criterio a futuro</span></div>
  <div class="stat{r(1)}"><b data-count="4" data-dec="0">4</b><span>líneas de servicio en un solo sistema</span></div>
  <div class="stat{r(2)}"><b data-count="35" data-pre="+" data-suf="%">+35%</b><span>de recuperación en proyectos de cartera</span></div>
  <div class="stat{r(3)}"><b data-count="40" data-pre="−" data-suf="%">−40%</b><span>de DSO en casos de recuperación</span></div>
</div></div></section>

''' + clients_ribbon() + f'''
<section class="section"><div class="wrap">
  <div class="split">
    <div class="reveal"><span class="eyebrow">propuesta de valor</span><h2>De la lectura a la operación.</h2></div>
    <p class="lead reveal" style="--d:.1s">No empezamos por una solución: empezamos por leer su operación, su cartera y sus puntos de fricción. Después diseñamos, ejecutamos y medimos con evidencia.</p>
  </div>
  <div class="steps" style="margin-top:56px">
    <div class="step reveal"><h3>diagnóstico</h3><p>Leemos la operación, la cartera y los puntos de fricción antes de proponer una solución.</p></div>
    <div class="step{r(1)}"><h3>diseño</h3><p>Definimos canales, protocolos, equipo y respaldo jurídico según el contexto de cada cliente.</p></div>
    <div class="step{r(2)}"><h3>operación</h3><p>Ejecutamos con talento certificado, trazabilidad y supervisión permanente.</p></div>
    <div class="step{r(3)}"><h3>medición</h3><p>Medimos con EMDATA: indicadores claros para decidir mejor cada semana.</p></div>
  </div>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap">
  <div class="reveal" style="margin-bottom:40px"><span class="eyebrow">servicios</span><h2>Cuatro servicios, un equipo que responde por usted.</h2></div>
  <div class="grid g4">
''' + "".join(f'''<a class="svc-card{r(i)}" href="/servicios/#{s[0]}"><div class="rimg">{img(s[3],'Equipo de emdecob en '+s[1])}</div><div class="body"><h3>{s[1]}</h3><p>{s[2]}</p><span class="link-arrow">ver servicio <span class="arr">→</span></span></div></a>''' for i,s in enumerate(SVC)) + f'''
  </div>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap"><div class="band-dark">
  <div class="split">
    <div class="reveal"><span class="eyebrow">emdata</span><h2>Su operación completa, en una sola vista.</h2><p class="lead" style="margin:18px 0 28px">Tableros de inteligencia empresarial que unen ventas, logística, contabilidad, marketing, cartera y más, para decidir con datos, no con intuición.</p><a class="btn btn-light" href="/emdata/">conocer emdata <span class="arr" aria-hidden="true">→</span></a></div>
    <div class="dash-wrap reveal" style="--d:.15s">{dash_html()}</div>
  </div></div></div></section>

<section class="section" style="padding-top:0"><div class="wrap">
  <div class="reveal" style="margin-bottom:40px"><span class="eyebrow">resultados</span><h2>Casos con métrica, no con adjetivos.</h2></div>
  <div class="grid g3">
    <article class="hbox{r(0)}"><span class="num">contactabilidad</span><h3>68%</h3><p>de contactabilidad sobre la base gestionada, con 84% de conversión de las interacciones.</p><a class="more" href="/portafolio/#resultados">ver resultados →</a></article>
    <article class="hbox{r(1)}"><span class="num">cartera</span><h3>+8.000</h3><p>clientes asignados y aproximadamente $1.500 mil millones de capital recaudado.</p><a class="more" href="/portafolio/#resultados">ver resultados →</a></article>
    <article class="hbox{r(2)}"><span class="num">Servicios Jurídicos Integrales</span><h3>12 abogados · +400 demandas</h3><p>demandas mensuales en cartera con mora superior a 120 días.</p><a class="more" href="/portafolio/#servicios-juridicos-integrales">ver portafolio →</a></article>
  </div>
</div></section>

{eddy_block("eddy-saludo-der","Eddy, la mascota de emdecob, saludando","hablemos de su operación","Cuéntenos qué necesita leer, ordenar o recuperar. Eddy le conecta con el equipo que le propondrá un diagnóstico claro y sin compromiso.","/contacto/","hablemos",eyebrow="contacto",wa=True)}

<section class="section" style="padding-top:0"><div class="wrap">
  <div class="reveal" style="display:flex;justify-content:space-between;align-items:end;gap:20px;flex-wrap:wrap;margin-bottom:36px"><div><span class="eyebrow">insights</span><h2>Para decidir mejor.</h2></div><a class="link-arrow" href="/blog/">ver todo el blog <span class="arr">→</span></a></div>
  <div class="grid g3">{"".join(blog_card(a,i) for i,a in enumerate(ARTICLES[:3]))}</div>
</div></section>
'''
    h += footer()
    write('/', h)


def logo_src(n):
    for ext in ("webp","png","svg","jpg"):
        if os.path.exists(os.path.join(ROOT,"assets/img/clientes/cliente-%02d.%s"%(n,ext))): return "/assets/img/clientes/cliente-%02d.%s"%(n,ext), True
    return "/assets/img/clientes/placeholder-%02d.svg"%n, False

LOGO_ALT={16:'Logo de Banco Serfinanza',17:'Logo de E.S.E. Hospital Departamental Universitario del Quindío San Juan de Dios',18:'Logo del Comité de Cafeteros del Quindío'}
LOGO_DIMS={int(k):v for k,v in json.load(open(os.path.join(os.path.dirname(__file__),'logo_dims.json'))).items()}

def clients_ribbon(total=18):
    def tiles(dup):
        out=""
        for n in range(1,total+1):
            src,real=logo_src(n)
            alt="" if dup else (LOGO_ALT.get(n,"Logo de un cliente de emdecob (%02d)"%n) if real else "Espacio para el logo %02d"%n)
            w,h=LOGO_DIMS.get(n,(160,60))
            out+='<div class="logo-tile"><img src="%s" alt="%s" width="%d" height="%d" style="width:%dpx;height:%dpx" loading="lazy" decoding="async"></div>'%(src,alt,w,h,w,h)
        return '<div class="logos-set"%s>%s</div>'%(' aria-hidden="true"' if dup else "",out)
    return f'''<section class="section" style="padding-top:0" aria-label="Clientes que confían en emdecob"><div class="wrap">
  <div class="reveal" style="margin-bottom:20px"><span class="eyebrow">clientes</span><h2 style="font-size:clamp(1.5rem,2.8vw,2.1rem)">Organizaciones que confían en emdecob.</h2></div>
  <div class="logos-marquee"><div class="logos-track">{tiles(False)}{tiles(True)}</div></div>
</div></section>'''

def blog_card(a,i):
    return f'''<a class="svc-card reveal" style="--d:{i*0.08:.2f}s" href="/blog/{a['slug']}/"><div class="rimg">{img(a['img'],a['alt'])}</div><div class="body"><span class="eyebrow" style="margin:0">{a['cat']}</span><h3>{a['title']}</h3><span class="link-arrow">leer artículo <span class="arr">→</span></span></div></a>'''

def dash_html():
    bars="".join(f'<span style="--h:{v}%;--i:{i}"></span>' for i,v in enumerate([42,58,50,72,64,86,78,92]))
    return f'''<div class="dash" role="img" aria-label="Tablero EMDATA de ejemplo con indicadores de recaudo, cartera y contactos efectivos">
<span class="floating">datos de ejemplo</span>
<div class="top"><i></i><i></i><i></i><span>emdata · vista general</span></div>
<div class="kpis"><div class="kpi"><small>recaudo del mes</small><b data-count="87" data-suf="%">87%</b><em>▲ 6,4 pts</em></div><div class="kpi"><small>cartera en mora</small><b data-count="12.4" data-dec="1" data-suf="%">12,4%</b><em>▼ 2,1 pts</em></div><div class="kpi"><small>contactos efectivos</small><b data-count="64" data-suf="%">64%</b><em>▲ 9 pts</em></div></div>
<div class="charts"><div class="chart"><small>gestión semanal</small><div class="bars">{bars}</div></div>
<div class="chart"><small>tendencia</small><div class="line"><svg viewBox="0 0 120 70" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#00A53E" stop-opacity=".6"/><stop offset="1" stop-color="#00A53E" stop-opacity="0"/></linearGradient></defs><path class="ar" d="M0 55 L20 44 L40 48 L60 30 L80 34 L100 14 L120 8 L120 70 L0 70Z"/><path class="ln" pathLength="1" d="M0 55 L20 44 L40 48 L60 30 L80 34 L100 14 L120 8"/></svg></div>
<div class="donut"><svg viewBox="0 0 100 100" aria-hidden="true"><circle class="bg" cx="50" cy="50" r="40"/><circle class="fg" cx="50" cy="50" r="40"/></svg><b>72%</b></div></div></div></div>'''

# ============================ BLOG DATA ============================
from articles_data import ARTICLES
