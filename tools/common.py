# -*- coding: utf-8 -*-
"""Plantillas compartidas: head SEO/GEO, header, footer, helpers."""
import json, os, re, urllib.parse
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ======= CONFIGURACIÓN (editar aquí; ver README) =======
CFG = dict(
    DOMAIN="https://emdecob.com",
    NAME="emdecob",
    LEGAL="EMDECOB",
    TAGLINE="Agilidad corporativa BPS",
    CITY="Armenia", REGION="Quindío", REGION_ISO="CO-QUI", COUNTRY="CO",
    LAT="4.5339", LNG="-75.6811",
    EMAIL="marketingemdecob@gmail.com",
    ADDRESS="Cra 19 # 15 Norte - 40 Local 11", MAPS="https://maps.app.goo.gl/3HkMasRBhxpPtGS17",
    HOURS="Lunes a viernes · 8:00 a. m. - 5:30 p. m.",
    PHONE="+573246180051", PHONE_TXT="324 618 0051",
    YOUTUBE="https://www.youtube.com/@emdecob",  # POR CONFIRMAR
    INSTAGRAM="https://www.instagram.com/emdecob_sas",
    FACEBOOK="https://www.facebook.com/profile.php?id=61583282708375",
    LINKEDIN="https://www.linkedin.com/in/emdecobsasbps/",
    WHATSAPP="573246180051",
    WA_TEXT="Hola emdecob, quiero hablar sobre mi operación.",
    JURICOB="https://juricob.emdecob.com/",
)
KEYWORDS = ("emdecob, Contact Center Multicanal, Gestión Integral de Cobro, Servicios Jurídicos Integrales, Transformación Digital y Analítica de Datos, contact center Armenia, call center Armenia Quindío, recuperación de cartera, cobranza prejurídica, "
            "cobranza jurídica, propiedad horizontal, cartera de copropiedades, servicios jurídicos empresariales, EMDATA, "
            "inteligencia empresarial, Power BI, tablero de datos, BPS, outsourcing de procesos, cobranza humana, "
            "atención omnicanal, gestión de cartera Colombia, Eje Cafetero, JURICOB, seguimiento judicial, procesos judiciales masivos, gestión de cartera en propiedad horizontal")

PH_SUB = ("gestion-cartera-propiedad-horizontal","Gestión de cartera en propiedad horizontal")

SVC = [
    ("contact-center", "Contact Center Multicanal",
     "Conversaciones que resuelven: atendemos a sus clientes por voz, WhatsApp, correo y redes, con personas capacitadas y una sola historia por cliente.",
     "foto-asesora-escritorio-laptop",
     "Detrás de cada llamada hay una persona que quiere ser escuchada. Nuestro equipo atiende, orienta, cobra con respeto y fideliza por todos los canales, sin que su cliente tenga que repetir su historia cada vez que escribe o llama.",
     ["Agentes especializados en gestión de cartera, con atención y cobranza humana en voz, WhatsApp, correo, chat y redes","Plataformas y herramientas tecnológicas especializadas para tener una sola historia por cliente","Indicadores claros: contactos efectivos, nivel de servicio y satisfacción"],
     "personas que escuchan, canales que conectan"),
    ("gestion-integral-de-cobro", "Gestión Integral de Cobro",
     "Acompañamos cada etapa del cobro, desde el recordatorio amable hasta la vía jurídica, cuidando la relación con su cliente, su copropiedad o su comunidad.",
     "foto-torre-helipuerto-amanecer",
     "Cobrar bien no es presionar: es ordenar, conversar y ofrecer alternativas reales de pago. Gestionamos su cartera, incluida la de propiedad horizontal, con estrategia por etapas, trato respetuoso y reportes que le dicen qué se recupera y por qué.",
     ["Cobro preventivo, administrativo, prejurídico y jurídico, priorizando la negociación y los acuerdos de pago","Cartera castigada y gestión de cartera en propiedad horizontal (copropiedades)","Reportes claros y trazabilidad de cada gestión"],
     "recuperar con respeto, medir con claridad"),
    ("servicios-juridicos-integrales", "Servicios Jurídicos Integrales",
     "Un equipo jurídico cercano que previene problemas antes de que lleguen y lo respalda con criterio cuando toca actuar.",
     "foto-ejecutiva-tomando-notas",
     "Somos especialistas en procesos ejecutivos de alto volumen, con una metodología que integra conocimiento jurídico, capacidad operativa, tecnología y talento humano. Lo acompañamos además con asesoría preventiva y, para la cartera, gestionamos la vía judicial con método y con JURICOB, nuestra plataforma propia de seguimiento judicial.",
     ["Asesoría preventiva, contratos y cumplimiento","Representación civil, comercial, laboral y administrativa","Gestión judicial masiva con seguimiento en JURICOB, nuestra plataforma propia"],
     "tranquilidad jurídica, todos los días"),
    ("transformacion-digital", "Transformación Digital y Analítica de Datos",
     "Convertimos sus datos dispersos en tableros que se entienden, para que usted decida con tranquilidad y a tiempo.",
     "foto-torre-cristal-verde",
     "Sus números ya cuentan una historia; solo hay que hacerla visible. Con EMDATA conectamos las fuentes de cualquier área de su empresa —ventas, logística, contabilidad, marketing, cartera—, automatizamos reportes y le mostramos, en una sola vista, cómo va su operación y qué conviene hacer después.",
     ["Tableros EMDATA para ventas, logística, contabilidad, marketing y cartera, con una sola versión de cada indicador","Automatización de reportes y procesos","Analítica para anticipar mora, rotación y flujo de caja"],
     "datos que por fin se entienden"),
]

def wa_url():
    return "https://wa.me/%s?text=%s"%(CFG['WHATSAPP'],urllib.parse.quote(CFG['WA_TEXT']))
WA_ATTR='target="_blank" rel="noopener" data-wa'

def hex_path(t=0.13):
    P=[(.5,0),(1,.25),(1,.75),(.5,1),(0,.75),(0,.25)]
    d=""
    n=len(P)
    for i,(x,y) in enumerate(P):
        px,py=P[i-1]; nx,ny=P[(i+1)%n]
        a=(x+t*(px-x), y+t*(py-y)); b=(x+t*(nx-x), y+t*(ny-y))
        d += ("M" if i==0 else "L")+"%.4f %.4f "%a + "Q%.4f %.4f %.4f %.4f "%(x,y,b[0],b[1])
    return d+"Z"

def load_logo():
    w,h=open(os.path.join(ROOT,'assets/img/logo-emdecob-path.txt')).read().split('\n',1)[0].split()
    d=open(os.path.join(ROOT,'assets/img/logo-emdecob-path.txt')).read().split('\n',1)[1]
    paths='<path pathLength="1" d="%s"/>'%d.strip()
    return float(w),float(h),paths

def esc(s): return s.replace('&','&amp;').replace('"','&quot;')

def img(name, alt, title=None, cls="", w=None, h=None, lazy=True, ext="webp"):
    t = title or alt
    a = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    size = (' width="%d" height="%d"'%(w,h)) if w else ''
    c = (' class="%s"'%cls) if cls else ''
    return '<img src="/assets/img/%s.%s" alt="%s" title="%s"%s%s%s>'%(name,ext,esc(alt),esc(t),size,a,c)

def head(path, title, desc, ld=None, og="foto-equipo-colaborando-aereo", keywords=KEYWORDS, noindex=False, article=False):
    url = CFG['DOMAIN']+path
    ldjson = "".join('<script type="application/ld+json">%s</script>'%json.dumps(x,ensure_ascii=False) for x in (ld or []))
    return f'''<!doctype html>
<html lang="es-CO" class="no-js">
<head>
<meta charset="utf-8">
<script>document.documentElement.className='js'</script>
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="keywords" content="{esc(keywords)}">
<meta name="author" content="emdecob">
<meta name="robots" content="{'noindex,follow' if noindex else 'index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1'}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="es-CO" href="{url}">
<link rel="alternate" hreflang="x-default" href="{url}">
<meta name="geo.region" content="{CFG['REGION_ISO']}">
<meta name="geo.placename" content="{CFG['CITY']}, {CFG['REGION']}, Colombia">
<meta name="geo.position" content="{CFG['LAT']};{CFG['LNG']}">
<meta name="ICBM" content="{CFG['LAT']}, {CFG['LNG']}">
<meta name="theme-color" content="#01633A">
<meta property="og:type" content="{'article' if article else 'website'}">
<meta property="og:site_name" content="emdecob">
<meta property="og:locale" content="es_CO">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{CFG['DOMAIN']}/assets/img/{og}.webp">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/icons/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/assets/icons/favicon-16.png">
<link rel="apple-touch-icon" href="/assets/icons/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700&family=Sora:wght@500;600;700&display=swap">
<link rel="stylesheet" href="/assets/css/styles.css">
{ldjson}
</head>'''

def org_ld():
    c=CFG
    org = {"@context":"https://schema.org","@type":["Organization","ProfessionalService"],"@id":c['DOMAIN']+"/#organization",
      "name":"emdecob","legalName":c['LEGAL'],"url":c['DOMAIN'],"slogan":"Agilidad corporativa BPS",
      "logo":c['DOMAIN']+"/assets/img/logo-emdecob.png","image":c['DOMAIN']+"/assets/img/foto-equipo-colaborando-aereo.webp",
      "description":"emdecob ofrece Contact Center Multicanal, Gestión Integral de Cobro, Servicios Jurídicos Integrales y Transformación Digital y Analítica de Datos (EMDATA) para operar con convicción y medir con honestidad.",
      "foundingDate":"2009","areaServed":[{"@type":"Country","name":"Colombia"},{"@type":"AdministrativeArea","name":"Quindío"},{"@type":"City","name":"Armenia"}],
      "hasMap":c["MAPS"],"openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"08:00","closes":"17:30"}],
      "address":{"@type":"PostalAddress","streetAddress":c["ADDRESS"],"addressLocality":c['CITY'],"addressRegion":c['REGION'],"addressCountry":c['COUNTRY']},
      "geo":{"@type":"GeoCoordinates","latitude":float(c['LAT']),"longitude":float(c['LNG'])},
      "sameAs":[c['YOUTUBE'],c['INSTAGRAM'],c['FACEBOOK'],c['LINKEDIN']],
      "knowsAbout":["Contact Center Multicanal","Gestión Integral de Cobro","Recuperación de cartera","Propiedad horizontal","Servicios Jurídicos Integrales","Gestión judicial masiva","JURICOB, plataforma de seguimiento judicial","Transformación Digital y Analítica de Datos","Power BI"],
      "hasOfferCatalog":{"@type":"OfferCatalog","name":"Servicios emdecob","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":x[1],"description":x[2]}} for x in SVC]}}
    if c['EMAIL']: org["email"]=c['EMAIL']
    if c['PHONE']: org["telephone"]=c['PHONE']
    site={"@context":"https://schema.org","@type":"WebSite","@id":c['DOMAIN']+"/#website","url":c['DOMAIN'],"name":"emdecob","inLanguage":"es-CO","publisher":{"@id":c['DOMAIN']+"/#organization"}}
    return [org,site]

def crumbs(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":CFG['DOMAIN']+u} for i,(n,u) in enumerate(items)]}

HEXDEFS = '<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs><clipPath id="hexclip" clipPathUnits="objectBoundingBox"><path d="%s"/></clipPath></defs></svg>'%hex_path()

def header(active):
    def a(href,label,key):
        cur=' aria-current="page"' if active==key else ''
        return f'<a class="nl" href="{href}"{cur}>{label}</a>'
    sub=f'<a class="sub" href="/servicios/#{PH_SUB[0]}">{PH_SUB[1]}</a>'
    dd="".join(f'<a href="/servicios/#{s[0]}">{s[1]}</a>'+(sub if s[0]=="gestion-integral-de-cobro" else "") for s in SVC)
    bcls=' class="cur-emdata"' if active in ('emdata','blog') else (' class="cur-eddy"' if active=='contacto' else '')
    return f'''<body{bcls}>
{HEXDEFS}
<a class="skip" href="#main">Saltar al contenido</a>
<header class="site-header" role="banner"><div class="wrap nav-bar">
  <a class="brand" href="/" aria-label="emdecob, ir al inicio"><img src="/assets/img/logo-emdecob.png" alt="emdecob, agilidad corporativa BPS" title="emdecob" width="159" height="42"></a>
  <button class="burger" aria-label="Abrir menú" aria-expanded="false"><span></span></button>
  <div class="nav-wrap">
  <nav class="nav" aria-label="Principal">
    {a('/','inicio','inicio')}
    <div class="dd{' current' if active=='servicios' else ''}"><button aria-haspopup="true" aria-expanded="false">servicios <span aria-hidden="true">▾</span></button><div class="dd-menu">{dd}</div></div>
    {a('/emdata/','emdata','emdata')}
    {a('/nosotros/','nosotros','nosotros')}
    {a('/blog/','blog','blog')}
    {a('/contacto/','contacto','contacto')}
  </nav>
  <div class="nav-cta">
    <a class="btn btn-ghost" href="{CFG['JURICOB']}" target="_blank" rel="noopener">ingresar a juricob <span class="arr" aria-hidden="true">↗</span></a>
    <a class="btn btn-primary" href="{wa_url()}" {WA_ATTR}>hablemos <span class="arr" aria-hidden="true">→</span></a>
  </div></div>
</div></header>
<main id="main">'''

def footer():
    w,h,paths=load_logo()
    def ic(p): return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="%s"/></svg>'%p
    yt=ic("M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.6 12 3.6 12 3.6s-7.5 0-9.4.5A3 3 0 0 0 .5 6.2C0 8.1 0 12 0 12s0 3.9.5 5.8a3 3 0 0 0 2.1 2.1c1.9.5 9.4.5 9.4.5s7.5 0 9.4-.5a3 3 0 0 0 2.1-2.1c.5-1.9.5-5.8.5-5.8s0-3.9-.5-5.8zM9.6 15.6V8.4l6.2 3.6-6.2 3.6z")
    ig=ic("M12 2.2c3.2 0 3.6 0 4.8.1 3.3.1 4.8 1.7 4.9 4.9.1 1.3.1 1.6.1 4.8s0 3.6-.1 4.8c-.1 3.2-1.7 4.8-4.9 4.9-1.3.1-1.6.1-4.8.1s-3.6 0-4.8-.1c-3.3-.1-4.8-1.7-4.9-4.9C2.2 15.6 2.2 15.2 2.2 12s0-3.6.1-4.8C2.4 3.9 4 2.4 7.2 2.3 8.4 2.2 8.8 2.2 12 2.2zM12 0C8.7 0 8.3 0 7.1.1 2.7.3.3 2.7.1 7.1 0 8.3 0 8.7 0 12s0 3.7.1 4.9c.2 4.4 2.6 6.8 7 7C8.3 24 8.7 24 12 24s3.7 0 4.9-.1c4.4-.2 6.8-2.6 7-7 .1-1.2.1-1.6.1-4.9s0-3.7-.1-4.9c-.2-4.4-2.6-6.8-7-7C15.7 0 15.3 0 12 0zm0 5.8a6.2 6.2 0 1 0 0 12.4 6.2 6.2 0 0 0 0-12.4zM12 16a4 4 0 1 1 0-8 4 4 0 0 1 0 8zm6.4-11.8a1.4 1.4 0 1 0 0 2.9 1.4 1.4 0 0 0 0-2.9z")
    fb=ic("M24 12.07C24 5.4 18.63 0 12 0S0 5.4 0 12.07C0 18.1 4.39 23.1 10.13 24v-8.44H7.08v-3.49h3.05V9.41c0-3.02 1.79-4.7 4.53-4.7 1.31 0 2.68.24 2.68.24v2.97h-1.51c-1.49 0-1.96.93-1.96 1.89v2.26h3.33l-.53 3.49h-2.8V24C19.61 23.1 24 18.1 24 12.07z")
    li=ic("M20.45 20.45h-3.56v-5.57c0-1.33-.03-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.07 2.07 0 1 1 0-4.13 2.07 2.07 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z")
    wa=ic("M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.65.07-.3-.15-1.26-.46-2.4-1.48-.89-.79-1.49-1.77-1.66-2.07-.17-.3-.02-.46.13-.61.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.07-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.8.37-.27.3-1.04 1.02-1.04 2.48 0 1.46 1.07 2.88 1.21 3.08.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.7.63.71.23 1.36.2 1.87.12.57-.08 1.76-.72 2.01-1.41.25-.7.25-1.29.17-1.41-.07-.12-.27-.2-.57-.35zM12.05 21.8h-.01a9.9 9.9 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 4.44-9.88 9.9-9.88 2.64 0 5.12 1.03 6.99 2.9a9.83 9.83 0 0 1 2.89 6.99c0 5.45-4.44 9.88-9.89 9.88zM20.52 3.45A11.8 11.8 0 0 0 12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L0 24l6.34-1.66a11.88 11.88 0 0 0 5.71 1.46h.01c6.55 0 11.89-5.34 11.89-11.89 0-3.18-1.24-6.16-3.43-8.46z")
    def soc(url,label,svg): return f'<a href="{url}" target="_blank" rel="noopener" aria-label="{label}" title="{label}">{svg}</a>'
    socials=soc(CFG['YOUTUBE'],"emdecob en YouTube",yt)+soc(CFG['INSTAGRAM'],"emdecob en Instagram",ig)+soc(CFG['FACEBOOK'],"emdecob en Facebook",fb)+soc(CFG['LINKEDIN'],"emdecob en LinkedIn",li)
    wabtn=f'<a class="wa-float" href="{wa_url()}" {WA_ATTR} aria-label="Iniciar conversación por WhatsApp" title="Escríbanos por WhatsApp">{wa}<span>escríbanos por whatsapp</span></a>'
    return f'''</main>
<footer class="site-footer" role="contentinfo"><div class="wrap">
  <div class="foot-top">
    <div>
      <svg class="foot-logo" viewBox="0 0 {w:.0f} {h:.0f}" role="img" aria-label="emdecob, agilidad corporativa BPS"><title>emdecob</title>{paths}</svg>
      <p class="foot-about">Aliados estratégicos para las organizaciones. Operamos con convicción y medimos con honestidad desde {CFG['CITY']}, {CFG['REGION']}.</p>
      <div class="social">{socials}</div>
    </div>
    <div><h4>servicios</h4><ul>{"".join(f'<li><a href="/servicios/#{s[0]}">{s[1]}</a></li>'+(f'<li class="sub"><a href="/servicios/#{PH_SUB[0]}">{PH_SUB[1]}</a></li>' if s[0]=="gestion-integral-de-cobro" else "") for s in SVC)}</ul></div>
    <div><h4>empresa</h4><ul><li><a href="/emdata/">emdata</a></li><li><a href="/nosotros/">nosotros</a></li><li><a href="/portafolio/">portafolio</a></li><li><a href="/blog/">blog</a></li></ul></div>
    <div><h4>contacto</h4><ul><li><a href="{wa_url()}" {WA_ATTR}>hablemos por whatsapp</a></li><li><a href="/contacto/">formulario de contacto</a></li><li><a href="/contacto/?tab=talento">únete al equipo</a></li><li><a href="/contacto/#demo-juricob">demo de juricob</a></li><li><a href="{CFG['JURICOB']}" target="_blank" rel="noopener">juricob ↗</a></li><li><a href="tel:{CFG['PHONE']}">{CFG['PHONE_TXT']}</a></li><li><a href="mailto:{CFG['EMAIL']}">{CFG['EMAIL']}</a></li><li><a href="{CFG['MAPS']}" target="_blank" rel="noopener">{CFG['ADDRESS']}, {CFG['CITY']} ↗</a></li><li>{CFG['HOURS']}</li></ul></div>
  </div>
  <div class="foot-bottom"><span>© 2026 emdecob · Todos los derechos reservados · x Tangente</span><span><a href="/politica-de-privacidad/">política de privacidad</a> · <a href="/terminos-y-condiciones/">términos y condiciones</a> · <a href="/politica-de-cookies/">cookies</a></span></div>
</div></footer>
{wabtn}
<script src="/assets/js/main.js" defer></script>
</body></html>'''

def eddy_block(src, alt, h2, text, btn_href, btn_label, rev=False, desk=False, eyebrow="", wa=False):
    cls="eddy-block"+(" rev" if rev else "")
    return f'''<section class="section"><div class="wrap"><div class="{cls} reveal">
  <div class="eddy-img{' desk' if desk else ''}"><span class="shadow" aria-hidden="true"></span>{img(src,alt)}</div>
  <div>{('<span class="eyebrow">%s</span>'%eyebrow) if eyebrow else ''}<h2>{h2}</h2><p class="lead">{text}</p>
  <a class="btn btn-primary" href="{btn_href}">{btn_label} <span class="arr" aria-hidden="true">→</span></a></div>
</div></div></section>'''

def cta_final(h="hablemos de su operación", p="Cuéntenos dónde se pierde tiempo, cartera o información. Le proponemos un diagnóstico sin compromiso.", btn="solicitar una asesoría"):
    return f'''<section class="section"><div class="wrap"><div class="cta-final reveal"><h2>{h}</h2><p class="lead">{p}</p>
<div class="actions"><a class="btn btn-light" href="/contacto/">{btn} <span class="arr" aria-hidden="true">→</span></a><a class="btn btn-outline-w" href="/portafolio/">ver portafolio</a></div></div></div></section>'''

import re as _re
_BRAND=_re.compile(r'(?<![\w@./\-])(emdecob|juricob|emdata)(?!\.(?:com|co)\b)(?![\w@\-])',_re.I)
_TAG=_re.compile(r'(<!--.*?-->|<[^>]+>)',_re.S)
_SKIP={'script','style','svg','title','noscript','textarea'}
def brandfix(html):
    """Marca emdecob, juricob y emdata siempre en minúsculas y en negrilla dentro del texto visible."""
    out=[];skip=0;bold=0;inbody=False
    for part in _TAG.split(html):
        if part.startswith('<!--'): out.append(part);continue
        if part.startswith('<'):
            m=_re.match(r'<(/?)([a-zA-Z0-9]+)',part)
            if m:
                close,tag=m.group(1)=='/',m.group(2).lower()
                if tag=='body' and not close: inbody=True
                if tag=='meta' and _re.search(r'(name|property)="(description|og:title|og:description|twitter:title|twitter:description)"',part):
                    part=_BRAND.sub(lambda m:m.group(1).lower(),part)
                if tag in _SKIP: skip+=(-1 if close else 1); skip=max(skip,0)
                if tag in ('strong','b'): bold+=(-1 if close else 1); bold=max(bold,0)
            out.append(_BRAND.sub(lambda m:m.group(1).lower(),part));continue
        if not inbody:
            out.append(_BRAND.sub(lambda m:m.group(1).lower(),part) if ('<title' in ''.join(out[-2:]) or False) else part);continue
        if skip: out.append(part);continue
        out.append(_BRAND.sub(lambda m:m.group(1).lower() if bold else '<strong class="bn">'+m.group(1).lower()+'</strong>',part))
    return ''.join(out)

def write(path, html):
    full=os.path.join(ROOT, path.strip('/'), 'index.html') if path!='/' else os.path.join(ROOT,'index.html')
    os.makedirs(os.path.dirname(full),exist_ok=True)
    open(full,'w',encoding='utf-8').write(brandfix(html))
