# -*- coding: utf-8 -*-
from common import *
from pages_a import r, ARTICLES, dash_html, blog_card

def hexhero(photo, alt, tag, sub="", cls=""):
    return f'''<div class="hexframe reveal {cls}"><div class="hex"></div><div class="photo">{img(photo,alt,lazy=False)}</div><div class="tag">{tag}<small>{sub}</small></div><img class="logo-mini" src="/assets/img/logo-emdecob.png" alt="" aria-hidden="true"></div>'''

def grouphero(photo, alt, tag, sub=""):
    return f'''<div class="pm pm-group reveal"><div class="pm-stage"><svg class="pm-lines" viewBox="0 0 100 100" aria-hidden="true"><polygon pathLength="1" points="50,1 97,26 97,74 50,99 3,74 3,26"/><polygon pathLength="1" points="50,6 92,29 92,71 50,94 8,71 8,29"/></svg><div class="pm-hex"><img class="pm-sym" src="/assets/img/isotipo-emdecob-blanco.png" alt="" aria-hidden="true"></div><div class="pm-photo">{img(photo,alt,lazy=False,w=1400,h=1085)}</div></div><div class="pm-tag"><b>{tag}</b><small>{sub}</small></div></div>'''

def faq_ld(items):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in items]}

# ============================ SERVICIOS ============================
def juricob_form(pid, cls):
    """Formulario para pedir la versión demo de JURICOB (mismos campos que juricob.emdecob.com)."""
    return f'''<div class="{cls} jur-form" id="{pid}"><img class="jur-logo" src="/assets/img/logo-juricob.png" alt="JURICOB, portal legal de emdecob" width="260" height="65" loading="lazy" decoding="async"><h2 style="margin-bottom:10px;font-size:1.8rem">solicitar demo de juricob</h2>
  <p class="lead" style="margin-bottom:24px">Déjenos sus datos y le damos acceso a la versión demo de JURICOB, nuestra plataforma propia de seguimiento judicial. También puede <a href="{CFG['JURICOB']}" target="_blank" rel="noopener" style="text-decoration:underline">ingresar a la plataforma</a>.</p>
  <form data-demo action="#" method="post" novalidate>
    <div class="row"><div class="field"><label for="{pid}-n">Nombre completo</label><input id="{pid}-n" name="nombre" required autocomplete="name"></div><div class="field"><label for="{pid}-emp">Empresa</label><input id="{pid}-emp" name="empresa" autocomplete="organization"></div></div>
    <div class="row"><div class="field"><label for="{pid}-e">Correo electrónico</label><input id="{pid}-e" name="email" type="email" required autocomplete="email"></div><div class="field"><label for="{pid}-t">Teléfono</label><input id="{pid}-t" name="telefono" type="tel" autocomplete="tel"></div></div>
    <div class="field"><label for="{pid}-m">Mensaje</label><textarea id="{pid}-m" name="mensaje" required></textarea></div>
    <input type="hidden" name="solicitud" value="demo-juricob">
    <div class="hp"><input name="web" tabindex="-1" autocomplete="off" aria-hidden="true"></div>
    <label class="consent"><input type="checkbox" required> Acepto la <a href="/politica-de-privacidad/" style="text-decoration:underline">política de privacidad</a>.</label>
    <div style="display:flex;gap:12px;flex-wrap:wrap"><button class="btn btn-primary" type="submit">solicitar demo <span class="arr" aria-hidden="true">→</span></button><a class="btn btn-ghost" href="{CFG['JURICOB']}" target="_blank" rel="noopener">ingresar a juricob <span class="arr" aria-hidden="true">↗</span></a></div>
  </form></div>'''

JUR_FEATS=[("Consulta de procesos","Consulta rápida y precisa de procesos judiciales en múltiples fuentes."),
 ("Sincronización de actuaciones","Actualización automática de actuaciones y movimientos del proceso."),
 ("Estados electrónicos","Publicaciones procesales, traslados, autos y documentos asociados al radicado."),
 ("Alertas y vencimientos","Notificaciones de términos, audiencias, vencimientos y novedades importantes."),
 ("Gestión de tareas","Tareas internas, responsables y seguimiento de actividades."),
 ("Administración multiempresa","Varias empresas desde un panel centralizado y seguro."),
 ("Usuarios y permisos","Control de roles, permisos y alcances por empresa y por usuario."),
 ("Facturación por radicados","Control de consumo por radicados activos, con simulador de tarifas."),
 ("Auditoría y trazabilidad","Registro detallado de acciones, consumos y estados de pago.")]
JUR_PLANS=[("plan básico","Vigilancia judicial esencial",["Sincronización diaria: Rama Judicial y SIC","Tablero inteligente de casos","Notificaciones automáticas por correo","Exportación de reportes a Excel","Buscador global de radicados","Soporte técnico"]),
 ("plan pro","Gestión operativa avanzada",["Todo lo incluido en el Plan Básico","Módulo de tareas y responsables","Estados y recordatorios para el equipo","Agenda legal de vencimientos","Roles y permisos detallados","Marca blanca con el logo de su empresa"])]


def two_lists(st,serv,ct,cap,style="min-height:0;padding:20px 24px;display:grid;gap:8px;font-size:16px;margin-bottom:24px"):
    li=lambda a:"".join('<li style="list-style:none">'+x+'</li>' for x in a)
    return f'''<div class="hbox two-lists" style="{style}"><h4>{st}</h4><ul>{li(serv)}</ul><h4>{ct}</h4><ul>{li(cap)}</ul></div>'''
JUR_SERV=["Estructuración y presentación de demandas ejecutivas.","Representación y seguimiento judicial.","Negociación y acuerdos de pago.","Asesoría jurídica integral."]
JUR_CAP=["Capacidad operativa para la presentación masiva de hasta 500 demandas ejecutivas al mes.","JURICOB, nuestra herramienta propia de seguimiento judicial.","Gestión comercial y judicial simultánea.","Control, trazabilidad y seguimiento individualizado."]
PH_SERV=["Gestión preventiva, administrativa y prejurídica.","Negociación y formalización de acuerdos de pago.","Análisis y segmentación de cartera.","Gestión judicial, previo análisis y concepto jurídico."]
PH_CAP=["Gestión comercial como primera estrategia de recuperación.","Seguimiento y reportes para administradores y consejos de administración.","Acompañamiento jurídico especializado.","Gestión humana, respetuosa y orientada a resultados."]
PH_TXT="Protegemos la sostenibilidad financiera de las copropiedades mediante una gestión integral de las cuotas de administración y extraordinarias vencidas, buscando un equilibrio entre la recuperación efectiva y la sana convivencia."
JUR_TXT="Somos especialistas en procesos ejecutivos de alto volumen, con una metodología que integra conocimiento jurídico, capacidad operativa, tecnología y talento humano."
I360_TXT="Entendemos que cada empresa tiene necesidades y desafíos diferentes. Por eso, diseñamos soluciones a la medida, integrando nuestros servicios de Contact Center, gestión jurídica, transformación digital y analítica de datos, según los objetivos de cada organización."
I360_DIF=["Flexibilidad en la contratación de servicios.","Soluciones personalizadas.","Integración de tecnología y talento humano.","Capacidad de adaptación y escalabilidad."]

def ph_section():
        return f'''<section class="section" id="gestion-cartera-propiedad-horizontal" style="padding-top:0"><div class="wrap"><div class="split">
  <div class="reveal" style="--d:.1s"><span class="eyebrow">Gestión Integral de Cobro · propiedad horizontal</span><h2>Gestión de cartera en propiedad horizontal.</h2><p class="lead" style="margin:16px 0 14px">La sostenibilidad financiera de una copropiedad depende, sobre todo, del pago oportuno de las cuotas de administración y extraordinarias: de ahí salen el mantenimiento, la seguridad y los servicios que todos usan. Por eso recuperar la cartera es una tarea de todos, y se hace con estrategia y con criterio de convivencia.</p><p class="lead" style="margin:0 0 14px">{PH_TXT}</p><p style="margin:0 0 18px;font-size:1.02rem">Tercerizar la cartera no significa iniciar una demanda de inmediato: nuestra gestión no implica acudir directamente a la vía judicial. Priorizamos la gestión comercial y los acuerdos de pago, y solo se evalúa la vía judicial después de un análisis y concepto jurídico.</p>{two_lists("Servicios",PH_SERV,"Capacidades diferenciales",PH_CAP)}<div class="actions" style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-primary" href="/contacto/">solicitar una asesoría <span class="arr" aria-hidden="true">→</span></a><a class="btn btn-ghost" href="/blog/gestion-cartera-propiedad-horizontal-sostenibilidad-financiera/">leer el artículo</a></div></div>
  <div class="rimg reveal" style="aspect-ratio:4/3">{img("foto-torre-corporativa","Torre residencial administrada bajo el régimen de propiedad horizontal")}</div>
</div></div></section>'''

def jur_extra():
    steps=[("análisis jurídico","Cada caso se estudia antes de actuar."),("validación documental","Revisamos soportes y títulos antes de presentar."),("controles de calidad","Procedimientos estandarizados y revisión por etapas."),("seguimiento individualizado","Cada proceso tiene control y responsable.")]
    feats="".join(f'<article class="hbox{r(i)}"><span class="num">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></article>' for i,(t,d) in enumerate(JUR_FEATS))
    plans="".join(f'<article class="hbox compare{" em" if i else ""}{r(i)}"><span class="tag">{tag}{" · recomendado" if i else ""}</span><h3>{t}</h3><ul>{"".join("<li>"+x+"</li>" for x in l)}</ul></article>' for i,(tag,t,l) in enumerate(JUR_PLANS))
    st="".join(f'<article class="hbox{r(i)}"><span class="num">0{i+1}</span><h3>{t}</h3><p>{d}</p></article>' for i,(t,d) in enumerate(steps))
    return f'''<section class="section" id="gestion-judicial-masiva" style="padding-top:0"><div class="wrap">
  <div class="split" style="margin-bottom:36px"><div class="reveal"><span class="eyebrow">servicios jurídicos · gestión judicial masiva</span><h2>Método para procesos de alto volumen.</h2></div><p class="lead reveal" style="--d:.1s">Gestionar procesos judiciales masivos requiere más que un equipo de abogados: una metodología que permita escalar sin perder el rigor jurídico ni el criterio humano. Y la demanda no cierra la puerta a la negociación: gestión judicial y comercial avanzan juntas hacia acuerdos de pago efectivos.</p></div>
  <div class="grid g4">{st}</div>
</div></section>
<section class="section" id="juricob" style="padding-top:0"><div class="wrap">
  <div class="split" style="margin-bottom:36px"><div class="reveal"><span class="eyebrow">juricob · plataforma propia de seguimiento judicial</span><h2>Gestión judicial inteligente en una sola plataforma.</h2></div><p class="lead reveal" style="--d:.1s">JURICOB es la solución que desarrolló emdecob para consultar, vigilar y administrar procesos judiciales: actuaciones, estados electrónicos, publicaciones procesales, alertas, tareas y control multiempresa, desde una plataforma segura en la nube.</p></div>
  <div class="grid g3">{feats}</div>
  <p class="reveal" style="margin-top:24px;font-size:1.02rem">Beneficios: información centralizada, menos falsos positivos, mayor trazabilidad, ahorro de tiempo operativo, seguridad de la información, acceso desde cualquier lugar y alertas oportunas.</p>
</div></section>
<section class="section" style="padding-top:0"><div class="wrap">
  <div class="reveal" style="margin-bottom:30px"><span class="eyebrow">planes de juricob</span><h2>Dos planes según su operación.</h2></div>
  <div class="plans-split"><figure class="pcard reveal"><img class="sym" src="/assets/img/isotipo-emdecob-blanco.png" alt="" aria-hidden="true">{img("equipo-juan-jose-escobar","Juan José Escobar, Gerente General de emdecob",cls="ph",w=680,h=877)}<figcaption class="cap"><b>Juan José Escobar</b><span>Gerente General</span></figcaption></figure>
  <div class="grid g2">{plans}</div></div>
</div></section>
<section class="section" id="demo-juricob" style="padding-top:0"><div class="wrap">{juricob_form("demo-juricob-form","form show")}</div></section>'''

def servicios():
    ld=[crumbs([("Inicio","/"),("Servicios","/servicios/")]),
        {"@context":"https://schema.org","@type":"ItemList","name":"Servicios de emdecob","itemListElement":[{"@type":"ListItem","position":i+1,"name":s[1],"url":CFG['DOMAIN']+"/servicios/#"+s[0]} for i,s in enumerate(SVC+[PH_SUB])]}]
    h=head("/servicios/","Servicios | Contact Center Multicanal, Gestión Integral de Cobro, Jurídico y Datos · emdecob",
      "Cuatro servicios para operar con tranquilidad: Contact Center Multicanal, Gestión Integral de Cobro, Servicios Jurídicos Integrales y Transformación Digital y Analítica de Datos. Armenia, Quindío.",ld,og="foto-equipo-colaborando-aereo")
    h+=header('servicios')
    h+=f'''<section class="page-hero"><div class="wrap grid">
  <div><span class="eyebrow">servicios</span><h1>Servicios diseñados <em>para operar.</em></h1>
  <p class="lead">Un solo equipo atiende a sus clientes, cuida su cartera, protege su empresa y le muestra los datos con claridad. Usted deja de coordinar áreas separadas.</p>
  <div class="actions"><a class="btn btn-primary" href="{wa_url()}" {WA_ATTR}>hablemos <span class="arr" aria-hidden="true">→</span></a><a class="btn btn-ghost" href="/portafolio/">portafolio</a></div></div>
  {hexhero("equipo-tatiana-marin","Tatiana Marín, Directora Ejecutiva de emdecob","Tatiana Marín","Directora Ejecutiva · un sistema, no cuatro silos",cls="hx-person")}
</div></section>

<section class="section"><div class="wrap">
  <div class="split" style="margin-bottom:48px"><div class="reveal"><span class="eyebrow">un sistema conectado</span><h2>De la lectura a la operación.</h2></div><p class="lead reveal" style="--d:.1s">Cuatro servicios que se complementan. Empiece por el que más lo inquieta hoy o combínelos en una sola operación conectada.</p></div>
  <div class="grid g4">
    {"".join(f'<article class="hbox{r(i)}"><span class="num">0{i+1}</span><h3>{x[1]}</h3><p>{x[2]}</p><a class="more" href="#{x[0]}">ver servicio →</a></article>' for i,x in enumerate(SVC))}
  </div>
</div></section>
'''
    det=[(x[0],x[1],x[6][0].upper()+x[6][1:]+".",x[4],x[5],x[3]) for x in SVC]
    PERSP={'contact-center':'servicio-persp-1','gestion-integral-de-cobro':'servicio-persp-2','servicios-juridicos-integrales':'servicio-persp-3','transformacion-digital':'servicio-persp-4'}
    for i,(sid,name,t,p,lst,im) in enumerate(det):
        im=PERSP.get(sid,im)
        rev = i%2==1
        h+=f'''<section class="section" id="{sid}" style="padding-top:{'0' if i else '20px'}"><div class="wrap"><div class="split">
  <div class="rimg reveal" style="aspect-ratio:4/3;{'order:2' if rev else ''}">{img(im,'Equipo emdecob en '+name)}</div>
  <div class="reveal" style="--d:.1s"><span class="eyebrow">0{i+1} · {name}</span><h2>{t}</h2><p class="lead" style="margin:16px 0 18px">{p}</p>{two_lists('Servicios',JUR_SERV,'Capacidades diferenciales',JUR_CAP) if sid=='servicios-juridicos-integrales' else '<ul class="hbox" style="min-height:0;padding:20px 24px;display:grid;gap:8px;font-size:16px;margin-bottom:24px">'+''.join('<li style="list-style:none">✓ '+x+'</li>' for x in lst)+'</ul>'}<a class="btn btn-primary" href="/contacto/">solicitar una asesoría <span class="arr" aria-hidden="true">→</span></a></div>
</div></div></section>'''
        if sid=="gestion-integral-de-cobro": h+=ph_section()
        if sid=="servicios-juridicos-integrales": h+=jur_extra()
    h+=f'''<section class="section"><div class="wrap">
  <div class="reveal" style="margin-bottom:40px"><span class="eyebrow">modelo de trabajo</span><h2>Cómo trabajamos con usted.</h2></div>
  <div class="steps"><div class="step reveal"><h3>diagnóstico</h3><p>Leemos la operación y los puntos de fricción.</p></div><div class="step{r(1)}"><h3>diseño</h3><p>Definimos canales, protocolos y respaldo jurídico.</p></div><div class="step{r(2)}"><h3>operación</h3><p>Ejecutamos con trazabilidad y supervisión.</p></div><div class="step{r(3)}"><h3>medición</h3><p>Medimos con EMDATA y ajustamos.</p></div></div>
</div></section>
{eddy_block("eddy-frente-sonriendo","Eddy, mascota de emdecob, sonriendo","por dónde empezamos","Si no sabe cuál servicio necesita primero, empiece por un diagnóstico. Eddy y el equipo leen su operación y le proponen una ruta clara.","/contacto/","empezar por un diagnóstico",eyebrow="primer paso")}
'''+cta_final()+footer()
    write('/servicios/',h)

# ============================ EMDATA ============================
def emdata():
    ld=[crumbs([("Inicio","/"),("EMDATA","/emdata/")]),
        {"@context":"https://schema.org","@type":"Service","name":"EMDATA, inteligencia empresarial","provider":{"@id":CFG['DOMAIN']+"/#organization"},"areaServed":"Colombia","serviceType":"Inteligencia empresarial y tableros de datos","description":"Tableros de datos que unifican la información de ventas, logística, contabilidad, marketing, cartera, contact center y jurídico para decidir con evidencia."}]
    h=head("/emdata/","EMDATA | Inteligencia empresarial y tableros de datos · emdecob",
      "Más que visualizar datos, construimos soluciones que simplifican la operación: integración de datos, analítica y BI, automatización de procesos y soluciones a la medida, con inteligencia de negocios, programación e IA.",ld,og="foto-junta-directiva-datos")
    def pslide(f,name,role,i):
        return f'<div class="hs hs-p" aria-hidden="true"><img class="sym" src="/assets/img/isotipo-emdecob-blanco.png" alt="" aria-hidden="true">{img(f,name+", "+role+" de emdecob",cls="ph",lazy=(i>0))}<div class="cap"><b>{name}</b><span>{role}</span></div></div>'
    def dslide(f,t,c):
        return f'<div class="hs hs-d" aria-hidden="true">{img(f,t,cls="",lazy=True)}<div class="cap"><b>{t}</b><span>{c}</span></div></div>'
    ed_slides=pslide("equipo-karina-florez","Karina Flórez","Directora de Analítica de Datos",0)+dslide("emdata-tablero-pc-1","Tablero de cartera","recaudo, mora y contactos efectivos")+pslide("equipo-tatiana-marin","Tatiana Marín","Directora Ejecutiva",1)+dslide("emdata-tablero-pc-2","Indicadores en vivo","tendencia, segmentación y efectividad")
    h+=header('emdata')
    h+=f'''<section class="page-hero"><div class="wrap grid">
  <div><span class="eyebrow">emdata · producto de datos</span><h1 class="h1-long">Más que visualizar datos, <em>construimos soluciones que simplifican la operación.</em></h1><p class="lead">Nuestra capacidad va más allá de construir tableros: también automatizamos procesos y desarrollamos soluciones para operaciones complejas. Transformamos lo complejo en simple, integrando diferentes fuentes de datos y herramientas tecnológicas para optimizar procesos y construir soluciones a la medida de cada empresa.</p>
  <div class="actions"><a class="btn btn-primary" href="/contacto/">solicitar una demo <span class="arr" aria-hidden="true">→</span></a><a class="btn btn-ghost" href="#diferente">por qué es diferente</a></div></div>
  <div class="hero-stage" aria-label="Galería animada de EMDATA">
    <svg class="hero-hexlines" viewBox="0 0 100 100" aria-hidden="true"><polygon pathLength="1" points="50,2 96,26 96,74 50,98 4,74 4,26"/><polygon pathLength="1" points="50,8 90,30 90,70 50,92 10,70 10,30"/><polygon pathLength="1" points="50,14 84,34 84,66 50,86 16,66 16,34"/></svg>
    {ed_slides}
    <div class="chip c1"><i></i>datos que conectan</div>
    <div class="chip c2"><i></i>decisiones con evidencia</div>
  </div>
</div></section>

<section class="section" id="capacidades" style="padding-top:20px"><div class="wrap">
  <div class="split" style="margin-bottom:40px"><div class="reveal"><span class="eyebrow">servicios y capacidades</span><h2>Transformamos lo complejo en simple.</h2></div><p class="lead reveal" style="--d:.1s">Integramos diferentes fuentes de datos y herramientas tecnológicas para optimizar procesos y construir soluciones a la medida de cada empresa.</p></div>
  <div class="grid g4">
    {"".join(f'<article class="hbox{r(i)}"><span class="num">0{i+1}</span><h3>{t}</h3><p>{p}</p></article>' for i,(t,p) in enumerate([("Integración de datos","Conexión, procesamiento y consolidación de diferentes fuentes de información."),("Analítica de datos y BI","Tableros interactivos e indicadores personalizados para diferentes áreas empresariales."),("Automatización de procesos","Simplificación de tareas operativas, reducción de tiempos y optimización de recursos."),("Desarrollo de soluciones a la medida","Creación de portales y aplicativos para gestionar operaciones complejas.")]))}
  </div>
  <p class="lead reveal" style="margin-top:28px">Todo esto respaldado por herramientas de inteligencia de negocios, programación e inteligencia artificial.</p>
</div></section>

<section class="section" id="diferente"><div class="wrap">
  <div class="reveal" style="margin-bottom:44px"><span class="eyebrow">comparativo</span><h2>No es un software más.</h2><p class="lead" style="margin-top:14px">Un software tradicional se instala y se entrega. EMDATA se diseña con su operación y se acompaña todos los días.</p></div>
  <div class="grid g2">
    <article class="hbox compare{r(0)}"><span class="tag">software tradicional</span><h3>Una herramienta que usted debe aprender</h3><ul><li>Reportes estáticos y manuales</li><li>Datos dispersos en varios sistemas</li><li>Implementación genérica</li><li>Soporte reactivo cuando algo falla</li></ul></article>
    <article class="hbox compare em{r(1)}"><span class="tag">emdata</span><h3>Un equipo que lee su operación con usted</h3><ul><li>Tableros vivos y actualizados</li><li>Una sola versión de cada indicador</li><li>Diseñado para su cartera y su proceso</li><li>Acompañamiento, analítica e IA predictiva</li></ul></article>
  </div>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap">
  <div class="reveal" style="margin-bottom:44px"><span class="eyebrow">módulos</span><h2>Todas las áreas de su empresa en una sola vista.</h2><p class="lead" style="margin-top:14px">EMDATA no se limita a la cobranza: se adapta a las áreas que usted necesite medir.</p></div>
  <div class="plans-split mod-split"><figure class="pcard pcard-side reveal"><img class="sym" src="/assets/img/isotipo-emdecob-blanco.png" alt="" aria-hidden="true">{img("equipo-karina-florez","Karina Flórez, Directora de Analítica de Datos de emdecob, de perfil",cls="ph",w=680,h=883)}<figcaption class="cap"><b>Karina Flórez</b><span>Directora de Analítica de Datos</span></figcaption></figure>
  <div class="grid g2">
    {"".join(f'<article class="hbox{r(i)}"><span class="num">0{i+1}</span><h3>{t}</h3><p>{p}</p></article>' for i,(t,p) in enumerate([("ventas","Seguimiento comercial, metas y conversión por canal."),("marketing","Resultado de campañas, costo por cliente y canales que mejor responden."),("logística","Inventarios, tiempos de entrega y costos de operación."),("contabilidad","Ingresos, gastos y control contable en un solo lugar."),("finanzas","Flujo de caja, indicadores financieros y proyecciones."),("cartera","Mora, recaudo, segmentación y efectividad de gestión."),("contact center","Contactos efectivos, nivel de servicio y calidad."),("jurídico","Procesos, etapas, términos y riesgo por cliente."),("analítica e ia","Proyecciones de caja, campañas, mora y rotación.")]))}
  </div></div>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap">
  <div class="reveal" style="margin-bottom:44px"><span class="eyebrow">proceso</span><h2>De los datos a una decisión.</h2></div>
  <div class="proc-wrap"><div class="dash-sm reveal">{dash_html()}</div>
  <div class="grid g2">
    {"".join(f'<article class="hbox{r(i)}"><span class="num">paso 0{i+1}</span><h3>{t}</h3><p>{p}</p></article>' for i,(t,p) in enumerate([("conectar","Integramos sus fuentes: ventas, contabilidad, inventarios, cartera, telefonía, ERP y hojas de cálculo."),("ordenar","Unificamos definiciones y limpiamos la información."),("visualizar","Construimos tableros claros para cada rol."),("decidir","Alertas, tendencias y analítica predictiva para actuar a tiempo.")]))}
  </div></div>
</div></section>
{eddy_block("eddy-escritorio","Eddy, mascota de emdecob, trabajando frente a su computador","vea su operación con otros ojos","Agende una demostración y mire sus ventas, su logística, su cartera y el resto de sus áreas en una sola pantalla. Eddy le muestra cómo.","/contacto/","solicitar una demo",rev=True,desk=True,eyebrow="demo")}
'''+cta_final("empiece a ver sus datos","Le mostramos EMDATA con información de su sector en una demostración corta.","solicitar una demo")+footer()
    write('/emdata/',h)

# ============================ NOSOTROS ============================
TEAM=[
    ("juan-jose-escobar","Juan José Escobar","Gerente General","Juan José Escobar, Gerente General de emdecob"),
    ("tatiana-marin","Tatiana Marín","Directora Ejecutiva","Tatiana Marín, Directora Ejecutiva de emdecob"),
    ("martin-missie","Martín Missie","Director de Operaciones","Martín Missie, Director de Operaciones de emdecob"),
    ("julian-cuartas","Julián Cuartas","Director de Propiedad Horizontal","Julián Cuartas, Director de Propiedad Horizontal de emdecob"),
    ("paul-jaramillo","Paul Jaramillo","Director FNA","Paul Jaramillo, Director FNA de emdecob"),
    ("karina-florez","Karina Flórez","Directora de Analítica de Datos","Karina Flórez, Directora de Analítica de Datos de emdecob"),
    (None,"Nombre y apellido","Cargo por definir","Integrante del equipo de emdecob"),
    (None,"Nombre y apellido","Cargo por definir","Integrante del equipo de emdecob"),
    (None,"Nombre y apellido","Cargo por definir","Integrante del equipo de emdecob"),
    (None,"Nombre y apellido","Cargo por definir","Integrante del equipo de emdecob"),
    (None,"Nombre y apellido","Cargo por definir","Integrante del equipo de emdecob"),
  ]
def team_rows():
    def fig(i,ph,nm,cg,alt):
        return f'''<figure class="pm{r(i%3)}{" pm-pending" if ph is None else ""}"><div class="pm-stage"><svg class="pm-lines" viewBox="0 0 100 100" aria-hidden="true"><polygon pathLength="1" points="50,1 97,26 97,74 50,99 3,74 3,26"/><polygon pathLength="1" points="50,6 92,29 92,71 50,94 8,71 8,29"/></svg><div class="pm-hex"><img class="pm-sym" src="/assets/img/isotipo-emdecob-blanco.png" alt="" aria-hidden="true"></div><div class="pm-photo">{img("equipo-"+ph,alt,w=680,h=883) if ph else ""}</div></div><figcaption><h3>{nm}</h3><p>{cg}</p></figcaption></figure>'''
    allf=[fig(i,*m) for i,m in enumerate(TEAM)]
    return '<div class="team-row t5">'+"".join(allf[:5])+'</div><div class="team-row t6">'+"".join(allf[5:])+'</div>'

def nosotros():
    ld=[crumbs([("Inicio","/"),("Nosotros","/nosotros/")]),
        {"@context":"https://schema.org","@type":"VideoObject","name":"Manifiesto emdecob","description":"Video manifiesto de emdecob: aliados estratégicos para las organizaciones.","thumbnailUrl":CFG['DOMAIN']+"/assets/video/manifiesto-emdecob-poster.jpg","contentUrl":CFG['DOMAIN']+"/assets/video/manifiesto-emdecob-960x540.mp4","uploadDate":"2026-11-27","width":960,"height":540,"inLanguage":"es"}]
    h=head("/nosotros/","Nosotros | Aliados estratégicos para las organizaciones · emdecob",
      "Conozca a emdecob: nuestro manifiesto, lo que sostiene nuestra identidad, cómo trabajamos y las personas que responden por la operación. Armenia, Quindío.",ld,og="foto-junta-directiva-datos")
    h+=header('nosotros')
    h+=f'''<section class="page-hero"><div class="wrap grid">
  <div><span class="eyebrow">nosotros</span><h1>Aliados estratégicos <em>para las organizaciones.</em></h1><p class="lead">Integramos conocimiento especializado, tecnología y talento humano para impulsar el crecimiento de las empresas que confían en nosotros.</p><div class="actions"><a class="btn btn-primary" href="{wa_url()}" {WA_ATTR}>hablemos <span class="arr" aria-hidden="true">→</span></a></div></div>
  {grouphero("equipo-directivos-grupo","Directivos de emdecob con camisa blanca y el logo de la empresa","Aliados para crecer","emdecob, siempre contigo")}
</div></section>

<section class="section"><div class="wrap"><div class="manifesto">
  <div class="reveal"><span class="eyebrow">manifiesto</span><blockquote>Creemos que una empresa crece cuando <span>entiende su operación</span>, cuida a sus clientes y decide con evidencia. Por eso operamos con convicción y medimos con honestidad.</blockquote><p class="lead" style="margin-top:20px">Cada proceso que asumimos lo tratamos como propio: con ética, rigor y cercanía.</p></div>
  <div class="video16 reveal" style="--d:.12s"><video preload="metadata" playsinline poster="/assets/video/manifiesto-emdecob-poster.jpg" width="960" height="540" title="Manifiesto emdecob" aria-label="Video manifiesto de emdecob" ><source src="/assets/video/manifiesto-emdecob-960x540.mp4" type="video/mp4"><track kind="subtitles" srclang="es" label="Español" src="/assets/video/manifiesto-emdecob.vtt" default></video><button class="pp" type="button" aria-label="Reproducir video">▶</button></div>
</div></div></section>

<section class="section" style="padding-top:0"><div class="wrap">
  <div class="reveal" style="margin-bottom:44px"><span class="eyebrow">identidad</span><h2>Lo que sostiene nuestra identidad.</h2></div>
  <div class="grid g3">
  {"".join(f'<article class="hbox{r(i)}"><span class="num">{n}</span><h3>{t}</h3><p>{p}</p></article>' for i,(n,t,p) in enumerate([
    ("misión","impulsar el crecimiento","Fortalecer a las organizaciones con soluciones integrales que articulan conocimiento especializado, tecnología y talento humano."),
    ("visión","aliado de reconocimiento nacional","Consolidarnos como aliado estratégico empresarial, anticipándonos a los desafíos y contribuyendo a la evolución de las empresas."),
    ("confianza","transparencia y coherencia","Construimos relaciones sólidas cumpliendo nuestros compromisos."),
    ("compromiso","sus objetivos son los nuestros","Asumimos cada desafío con responsabilidad, dedicación y orientación a resultados."),
    ("integridad","ética en cada decisión","Actuamos con honestidad y responsabilidad en cada proceso y relación."),
    ("innovación y excelencia","rigor que genera valor","Integramos tecnología y nuevas perspectivas con calidad y atención al detalle."),
  ]))}
  </div>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap">
  <div class="reveal" style="margin-bottom:44px"><span class="eyebrow">método</span><h2>Cómo trabajamos.</h2></div>
  <div class="grid g4">
  {"".join(f'<article class="hbox{r(i)}"><span class="num">0{i+1}</span><h3>{t}</h3><p>{p}</p></article>' for i,(t,p) in enumerate([("leemos primero","Diagnosticamos la operación antes de proponer una solución."),("diseñamos a la medida","Canales, protocolos y equipo según el contexto de cada cliente."),("operamos con trazabilidad","Cada gestión queda registrada y es auditable."),("medimos y mejoramos","Indicadores compartidos en EMDATA para decidir juntos.")]))}
  </div>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap">
  <div class="reveal" style="margin-bottom:44px"><span class="eyebrow">equipo</span><h2>Las personas que responden por la operación.</h2><p class="lead" style="margin-top:12px">Un equipo directivo cercano, con experiencia en cobro, operación, jurídico y datos.</p></div>
  <div class="team team-rows">
  {team_rows()}
  </div>
</div></section>
{eddy_block("eddy-saludo-izq","Eddy, mascota de emdecob, celebrando","¿quieres conocer el equipo?","Escríbanos y conozca de cerca a las personas que operan su cartera, sus llamadas y sus datos. Eddy ya está listo para presentarlos.","/contacto/","conocer al equipo",rev=True,eyebrow="conversemos")}
'''+footer()
    write('/nosotros/',h)

# ============================ BLOG ============================
def blog():
    ld=[crumbs([("Inicio","/"),("Blog","/blog/")]),{"@context":"https://schema.org","@type":"Blog","name":"Blog de emdecob","url":CFG['DOMAIN']+"/blog/","inLanguage":"es-CO"},
        faq_ld(FAQS)]
    h=head("/blog/","Blog | Cobro, Contact Center Multicanal, jurídico y datos · emdecob",
      "Artículos de emdecob sobre cobranza humana, plataformas omnicanal, datos visibles con EMDATA, cartera en propiedad horizontal, respaldo jurídico y gestión judicial masiva en Colombia.",ld,og="foto-recepcion-oficina-moderna")
    h+=header('blog')
    h+=f'''<section class="page-hero"><div class="wrap">
  <div style="max-width:780px"><span class="eyebrow">blog</span><h1>Ideas para <em>operar mejor.</em></h1><p class="lead">Cobranza, contact center, datos y respaldo jurídico explicados de forma clara, con casos y criterios que puede aplicar mañana.</p></div>
  <div class="photo-hero reveal" style="margin-top:44px;aspect-ratio:21/9">{img("blog-portada","Equipo de emdecob en un espacio de trabajo corporativo",lazy=False)}</div>
</div></section>
<section class="section" style="padding-top:20px"><div class="wrap"><div class="gallery">
{"".join(f'<a class="gal-item reveal" href="/blog/{a["slug"]}/" style="--d:{(i%3)*0.08:.2f}s">{img(a["img"],a["alt"])}<div class="ov"><span class="cat">{a["cat"]}</span><h3>{a["title"]}</h3><span class="rd">leer artículo →</span></div></a>' for i,a in enumerate(ARTICLES))}
</div></div></section>
<section class="section" style="padding-top:0"><div class="wrap"><div class="faq-intro reveal" style="margin-bottom:30px"><span class="eyebrow">preguntas frecuentes</span><h2>Si tienen alguna pregunta.</h2></div>
<div class="split" style="align-items:start"><div class="eddy-img reveal">{img("eddy-pose-3d","Eddy, mascota de emdecob, saludando")}</div>
<div class="faq reveal" style="--d:.1s">{"".join(f'<details{" open" if i==0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(FAQS))}</div></div></div></section>
'''+cta_final("¿hablamos de su caso?","Si su duda no está aquí, escríbanos. Respondemos con claridad y sin compromiso.","escribirnos")+footer()
    write('/blog/',h)

FAQS=[("¿Qué servicios ofrece emdecob?","Cuatro servicios: Contact Center Multicanal, Gestión Integral de Cobro (que incluye la gestión de cartera en propiedad horizontal), Servicios Jurídicos Integrales (con JURICOB, nuestra plataforma de seguimiento judicial) y Transformación Digital y Analítica de Datos con EMDATA."),
      ("¿Dónde opera emdecob?","Operamos desde Armenia, Quindío, y atendemos organizaciones en Colombia."),
      ("¿Qué es EMDATA?","Es nuestro producto de inteligencia empresarial: tableros que unifican la información de ventas, logística, contabilidad, marketing, cartera, contact center y jurídico para decidir con evidencia. No se limita a la cobranza."),
      ("¿Qué es JURICOB?","Es la plataforma propia de emdecob para el seguimiento de procesos judiciales: consulta de procesos, actuaciones, estados electrónicos, alertas de vencimientos, tareas y control multiempresa. Puede solicitar la versión demo desde la página de contacto."),
      ("¿Entregar la cartera de mi copropiedad significa demandar de inmediato?","No. Priorizamos la gestión comercial, la negociación y los acuerdos de pago efectivos. La vía judicial es la última instancia y solo se recomienda tras un análisis y un concepto jurídico."),
      ("¿Cómo empiezo con emdecob?","Escríbanos desde la página de contacto. Hacemos un diagnóstico de su operación y le proponemos una ruta de trabajo."),
      ("¿Cómo puedo hacer parte del equipo?","En la página de contacto elija la opción “talento” y envíe su hoja de vida con el formulario.")]

def render_body(items):
    out=[]
    for p in items:
        if isinstance(p,list): out.append('<ul class="prose-list">'+''.join('<li>%s</li>'%x for x in p)+'</ul>')
        elif p.startswith('## '): out.append('<h2 style="font-size:1.5rem;margin-top:14px">%s</h2>'%p[3:])
        elif p.startswith('> '): out.append('<p class="prose-note">%s</p>'%p[2:])
        else: out.append('<p>%s</p>'%p)
    return ''.join(out)

ART_SVC={
 "plataformas-omnicanal-cobranza-humana":("contact-center","Contact Center Multicanal","Conozca cómo atendemos y cobramos con personas, apoyadas en plataformas y herramientas especializadas."),
 "importancia-datos-visibles-emdata":("transformacion-digital","Transformación Digital y Analítica de Datos","Vea cómo EMDATA convierte la información de cualquier área de su empresa en tableros claros."),
 "antes-y-despues-llamada-call-center":("contact-center","Contact Center Multicanal","Conozca a los agentes especializados que gestionan su cartera con trato humano."),
 "17-anos-experiencia-criterio-a-futuro":("","Nuestros cuatro servicios","Contact Center Multicanal, Gestión Integral de Cobro, Servicios Jurídicos Integrales y Transformación Digital, en un solo equipo."),
 "gestion-cartera-propiedad-horizontal-sostenibilidad-financiera":("gestion-cartera-propiedad-horizontal","Gestión de cartera en propiedad horizontal","Parte de nuestra Gestión Integral de Cobro: negociación primero, vía judicial como última instancia."),
 "respaldo-juridico-empresa":("servicios-juridicos-integrales","Servicios Jurídicos Integrales","Asesoría preventiva, contratos, cumplimiento, representación y seguimiento judicial con JURICOB."),
 "aliado-especializado-procesos-judiciales-masivos":("servicios-juridicos-integrales","Servicios Jurídicos Integrales","Gestión judicial masiva con método y seguimiento en JURICOB, nuestra plataforma propia."),
}

def related_slider(cur):
    cards="".join(f'<a class="svc-card rel-card" href="/blog/{x["slug"]}/"><div class="rimg">{img(x["img"],x["alt"])}</div><div class="body"><span class="eyebrow" style="margin:0">{x["cat"]}</span><h3>{x["title"]}</h3><span class="link-arrow">leer artículo <span class="arr">→</span></span></div></a>' for x in ARTICLES if x["slug"]!=cur)
    return f'''<section class="section" style="padding-top:0" aria-label="Otros artículos del blog"><div class="wrap"><div class="rel-head"><div><span class="eyebrow">sigue leyendo</span><h2 style="font-size:clamp(1.6rem,3vw,2.2rem)">Otros artículos del blog.</h2></div><div class="rel-ctrl"><button type="button" class="rel-prev" aria-label="Artículos anteriores">←</button><button type="button" class="rel-next" aria-label="Artículos siguientes">→</button></div></div>
<div class="rel-slider" tabindex="0" aria-label="Deslice para ver más artículos">{cards}</div></div></section>'''

def article(a):
    url="/blog/%s/"%a['slug']
    ld=[crumbs([("Inicio","/"),("Blog","/blog/"),(a['title'],url)]),
        {"@context":"https://schema.org","@type":"Article","headline":a['title'],"description":a['lead'],"image":CFG['DOMAIN']+"/assets/img/%s.webp"%a['img'],"inLanguage":"es-CO","datePublished":"2026-11-27","author":{"@id":CFG['DOMAIN']+"/#organization"},"publisher":{"@id":CFG['DOMAIN']+"/#organization"},"mainEntityOfPage":CFG['DOMAIN']+url}]
    h=head(url,a['title']+" · emdecob",a['lead'],ld,og=a['img'],article=True)+header('blog')
    sid,sname,sdesc=ART_SVC[a['slug']]
    svc_cta=f'<aside class="svc-cta reveal"><span class="eyebrow">servicio relacionado</span><h3>{sname}</h3><p>{sdesc}</p><a class="btn btn-primary" href="/servicios/{("#"+sid) if sid else ""}">ver el servicio <span class="arr" aria-hidden="true">→</span></a></aside>'
    h+=f'''<article class="section" style="padding-top:150px"><div class="wrap" style="max-width:860px"><span class="eyebrow">{a['cat']}</span><h1 style="font-size:clamp(2rem,4.4vw,3.2rem)">{a['title']}</h1><p class="lead" style="margin:18px 0 32px">{a['lead']}</p>
<div class="photo-hero" style="aspect-ratio:16/9">{img(a['img'],a['alt'],lazy=False)}</div>
<div class="prose" style="margin-top:36px;display:grid;gap:18px">{render_body(a['body'])}</div>
{svc_cta}
<p style="margin-top:36px"><a class="link-arrow" href="/blog/"><span style="transform:rotate(180deg);display:inline-block">→</span> volver al blog</a></p></div></article>
'''+related_slider(a['slug'])+cta_final("¿quiere aplicarlo en su operación?","Hablemos y le mostramos cómo lo hacemos en emdecob.","hablemos")+footer()
    write(url,h)

# ============================ CONTACTO ============================
def contacto():
    ld=[crumbs([("Inicio","/"),("Contacto","/contacto/")]),{"@context":"https://schema.org","@type":"ContactPage","name":"Contacto emdecob","url":CFG['DOMAIN']+"/contacto/"}]
    h=head("/contacto/","Contacto | Hablemos de su operación o únase al equipo · emdecob",
      "Escriba a emdecob: formulario comercial para solicitar una asesoría, solicitud de demo de JURICOB o formulario de talento para enviar su hoja de vida. Armenia, Quindío, Colombia.",ld,og="foto-equipo-sonriendo-oficina")+header('contacto')
    svc="".join('<option>%s</option>'%s[1] for s in SVC)+'<option>gestión de cartera en propiedad horizontal</option><option>emdata</option><option>juricob</option><option>otro</option>'
    h+=f'''<section class="page-hero"><div class="wrap grid">
  <div><span class="eyebrow">contacto</span><h1>Conecte con <em>nuestro equipo.</em></h1><p class="lead">Elija el motivo de su mensaje. Si es comercial, le respondemos con una propuesta de diagnóstico. Si quiere conocer JURICOB, más abajo puede solicitar su versión demo. Si busca empleo, revisamos su perfil con atención.</p></div>
  <div class="photo-hero reveal">{img("foto-equipo-sonriendo-oficina","Equipo de emdecob sonriendo en la oficina",lazy=False)}</div>
</div></section>
<section class="section" style="padding-top:20px"><div class="wrap">
  <div class="choice reveal" role="tablist"><button type="button" data-tab="comercial" role="tab" aria-selected="true"><span class="ic" aria-hidden="true">💬</span><b>comercial</b><span class="s">Solicite una asesoría o una demo de EMDATA.</span></button>
  <button type="button" data-tab="talento" role="tab" aria-selected="false"><span class="ic" aria-hidden="true">🤝</span><b>talento</b><span class="s">Envíe su hoja de vida y haga parte del equipo.</span></button></div>
  <div style="height:24px"></div>
  <div class="form show" id="form-comercial"><h2 style="margin-bottom:24px;font-size:1.8rem">solicitar una asesoría</h2>
  <form data-demo action="#" method="post" novalidate>
    <div class="row"><div class="field"><label for="c-n">Nombre</label><input id="c-n" name="nombre" required autocomplete="given-name"></div><div class="field"><label for="c-a">Apellidos</label><input id="c-a" name="apellidos" required autocomplete="family-name"></div></div>
    <div class="row"><div class="field"><label for="c-e">Correo electrónico</label><input id="c-e" name="email" type="email" required autocomplete="email"></div><div class="field"><label for="c-t">Teléfono</label><input id="c-t" name="telefono" type="tel" autocomplete="tel"></div></div>
    <div class="row"><div class="field"><label for="c-s">Servicio de interés</label><select id="c-s" name="servicio">{svc}</select></div><div class="field"><label for="c-m">Método de contacto preferido</label><select id="c-m" name="metodo"><option>correo</option><option>teléfono</option><option>whatsapp</option></select></div></div>
    <div class="field"><label for="c-msg">Mensaje</label><textarea id="c-msg" name="mensaje" required></textarea></div>
    <div class="hp"><input name="web" tabindex="-1" autocomplete="off" aria-hidden="true"></div>
    <label class="consent"><input type="checkbox" required> Acepto la <a href="/politica-de-privacidad/" style="text-decoration:underline">política de privacidad</a>.</label>
    <button class="btn btn-primary" type="submit">enviar mensaje <span class="arr" aria-hidden="true">→</span></button>
  </form></div>
  <div class="form" id="form-talento"><h2 style="margin-bottom:24px;font-size:1.8rem">únase al equipo</h2>
  <form data-demo action="#" method="post" enctype="multipart/form-data" novalidate>
    <div class="row"><div class="field"><label for="t-n">Nombre completo</label><input id="t-n" name="nombre" required></div><div class="field"><label for="t-e">Correo electrónico</label><input id="t-e" name="email" type="email" required></div></div>
    <div class="row"><div class="field"><label for="t-t">Teléfono</label><input id="t-t" name="telefono" type="tel"></div><div class="field"><label for="t-r">Rol de interés</label><select id="t-r" name="rol"><option>Contact Center Multicanal</option><option>Gestión Integral de Cobro</option><option>Servicios Jurídicos Integrales</option><option>Transformación Digital y Analítica de Datos</option><option>administrativo</option></select></div></div>
    <div class="row"><div class="field"><label for="t-l">LinkedIn (opcional)</label><input id="t-l" name="linkedin" type="url"></div><div class="field"><label for="t-cv">Hoja de vida (PDF, máx. 5 MB)</label><input id="t-cv" name="cv" type="file" accept="application/pdf"></div></div>
    <div class="field"><label for="t-m">¿Por qué quiere trabajar en emdecob?</label><textarea id="t-m" name="motivacion"></textarea></div>
    <div class="hp"><input name="web" tabindex="-1" autocomplete="off" aria-hidden="true"></div>
    <label class="consent"><input type="checkbox" required> Autorizo el tratamiento de mis datos según la <a href="/politica-de-privacidad/" style="text-decoration:underline">política de privacidad</a>.</label>
    <button class="btn btn-primary" type="submit">enviar hoja de vida <span class="arr" aria-hidden="true">→</span></button>
  </form></div>
</div></section>
<section class="section" id="demo-juricob" style="padding-top:0"><div class="wrap"><div class="reveal" style="margin-bottom:24px"><span class="eyebrow">juricob · demo</span></div>{juricob_form("demo-juricob-form","form show")}</div></section>
<section class="section" style="padding-top:0"><div class="wrap"><div class="info-cards">
  <div class="info reveal"><h3>sede</h3><p><a href="{CFG['MAPS']}" target="_blank" rel="noopener" style="text-decoration:underline">{CFG['ADDRESS']}</a><br><small>{CFG['CITY']}, {CFG['REGION']} · Colombia</small></p></div>
  <div class="info reveal" style="--d:.04s"><h3>whatsapp y teléfono</h3><p><a href="{wa_url()}" {WA_ATTR} style="text-decoration:underline">{CFG['PHONE_TXT']}</a><br><small>iniciar conversación</small></p></div>
  <div class="info reveal" style="--d:.08s"><h3>correo</h3><p><a href="mailto:{CFG['EMAIL']}" style="text-decoration:underline">{CFG['EMAIL']}</a></p></div>
  <div class="info reveal" style="--d:.16s"><h3>horario</h3><p>Lunes a viernes<br><small>8:00 a. m. - 5:30 p. m.</small></p></div>
</div></div></section>
{eddy_block("eddy-saludo-der","Eddy, mascota de emdecob, saludando","¿buscas hacer parte del equipo?","Cuéntanos quién eres y qué sabes hacer. Eddy te acompaña en el primer paso: envía tu hoja de vida y la revisamos con atención.","/contacto/?tab=talento","enviar mi hoja de vida",eyebrow="talento")}
'''+footer()
    write('/contacto/',h)

# ============================ PORTAFOLIO ============================
PF=[("presentacion","Presentación","Quiénes somos hoy","foto-equipo-colaborando-aereo","Desde 2009 hemos recorrido un camino de trabajo constante, y esa trayectoria es la base de lo que somos hoy. Con el tiempo sumamos tecnología, analítica de datos y servicios jurídicos que fortalecieron y ampliaron nuestra propuesta de valor, sin perder nuestra esencia: personas que escuchan, cobran con respeto y acompañan a cada organización con criterio.",[("17","años de trayectoria"),("4","líneas de servicio conectadas")],None),
    ("contact-center","Contact Center Multicanal","Línea de servicio","foto-analistas-puesto-de-trabajo","Atención y gestión omnicanal con agentes especializados en gestión de cartera, apoyada en plataformas y herramientas tecnológicas especializadas, protocolos claros y seguimiento por indicadores como contactabilidad, conversión, nivel de servicio y satisfacción del cliente.",[("360°","visión del cliente")],None),
    ("gestion-integral-de-cobro","Gestión Integral de Cobro","Línea de servicio","foto-ejecutivos-revision-documentos","Cobro administrativo, prejurídico y jurídico en una sola operación, con una estrategia segmentada por perfil de deudor y reportes claros para quien confía su cartera.",[("3","etapas en una sola operación")],None),
    ("propiedad-horizontal","Cobro en Propiedad Horizontal","Línea de servicio","foto-torre-corporativa",PH_TXT+" Recuperar la cartera es clave para la sostenibilidad financiera de la copropiedad; por eso nuestra gestión prioriza la vía comercial y no implica acudir directamente a la vía judicial.",[("100%","trazabilidad de la gestión")],(PH_SERV,PH_CAP,"Servicios","Capacidades diferenciales")),
    ("servicios-juridicos-integrales","Servicios Jurídicos Integrales","Línea de servicio","foto-junta-directiva-datos",JUR_TXT,[("500","demandas ejecutivas al mes, capacidad de presentación masiva"),("12","abogados para demandas")],(JUR_SERV,JUR_CAP,"Servicios","Capacidades diferenciales")),
    ("transformacion-digital","Transformación Digital y Analítica de Datos","Línea de servicio","foto-reunion-trabajo-mesa","Tableros de inteligencia de negocios (EMDATA) para ventas, logística, contabilidad, marketing y cartera, agentes automatizados y aplicaciones a la medida que unifican sus fuentes de información para decidir con datos.",[("1","sola vista de la operación")],None),
    ("operacion-inteligente-de-cartera","Operación Inteligente de Cartera","Inteligencia artificial + agentes humanos","foto-escaleras-equipo-cenital","La tecnología prioriza, segmenta y automatiza; las personas negocian, escuchan y cierran. Esa combinación sostiene cada indicador de la operación.",[("IA","+ agentes humanos")],None),
    ("integracion-360","Integración 360","Todo conectado","foto-analistas-puesto-de-trabajo",I360_TXT,[("360°","operación conectada")],(None,I360_DIF,None,"Nuestros diferenciales")),
]
RESULTS=[("68 %","Tasa de contactabilidad","Nivel de contacto logrado sobre la base gestionada."),
 ("84 %","Tasa de conversión","Porcentaje de interacciones que se transforman en resultados efectivos."),
 ("76 %","Tasa de efectividad","Indicador integral del desempeño sobre el portafolio trabajado."),
 ("+8.000","Clientes asignados","Personas y empresas gestionadas en la operación."),
 ("$1.500 mil millones","Capital recaudado","Cifra aproximada de recaudo."),
 ("12","Abogados para demandas","Equipo jurídico dedicado a la operación."),
 ("+400","Demandas mensuales","Gestionadas en cartera con mora superior a 120 días.")]
CLIENTES=["Efigas","CrediOrbe","Camacol","Claro","Federación Nacional de Cafeteros","Fondo Nacional del Ahorro","Auteco","Cofincafé","Fenalco Quindío","Serfinanza","Hospital"]
def pf_lists(ex):
    if not ex: return ""
    sv,cp,st,ct=ex
    li=lambda a:"".join("<li>"+x+"</li>" for x in a)
    return '<div class="pf-lists">'+(f"<h4>{st}</h4><ul>{li(sv)}</ul>" if sv else "")+f"<h4>{ct}</h4><ul>{li(cp)}</ul></div>"

def portafolio():
    ld=[crumbs([("Inicio","/"),("Portafolio","/portafolio/")])]
    h=head("/portafolio/","Portafolio corporativo | Contact Center, Cobro, Jurídico y Datos · emdecob",
      "Portafolio corporativo de emdecob: Contact Center Multicanal, Gestión Integral de Cobro, Servicios Jurídicos Integrales y Transformación Digital, con resultados medibles y clientes de distintos sectores.",ld,og="foto-torre-corporativa")+header('')
    rows=""
    for i,(sid,t,cat,im,desc,k,ex) in enumerate(PF):
        kp="".join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in k)
        rows+=f'''<button class="pf-row reveal" id="{sid}" type="button" aria-expanded="false" style="--d:{i*0.05:.2f}s"><span class="n">{i:02d}</span><span class="t">{t}</span><span class="d">{cat}</span></button>
<div class="pf-panel" role="region" aria-label="{esc(t)}"><div class="pf-inner"><div class="im">{img(im,'Caso '+t+': '+cat)}</div><div class="tx"><span class="eyebrow" style="color:#9ff0bd">{cat}</span><h2>{t}</h2><p>{desc}</p>{pf_lists(ex)}<div class="kpis2">{kp}</div><button class="pf-close" type="button">cerrar ✕</button></div></div></div>'''
    res="".join(f'<div class="res reveal"><b>{a}</b><strong>{t}</strong><span>{d}</span></div>' for a,t,d in RESULTS)
    cli="".join(f'<li>{c}</li>' for c in CLIENTES)
    h+=f'''<section class="page-hero"><div class="wrap"><span class="eyebrow">portafolio</span><h1>Portafolio <em>corporativo.</em></h1><p class="lead">Somos una empresa quindiana de BPS y transformación digital, con operación desde 2009. Haga clic en una línea para ver el detalle.</p></div></section>
<section class="section" style="padding-top:20px"><div class="wrap"><div class="pf-list">{rows}</div></div></section>
<section class="section" style="padding-top:20px"><div class="wrap"><span class="eyebrow" id="resultados">resultados medibles</span><h2>Lo que medimos, <em>lo mostramos.</em></h2><div class="res-grid">{res}</div></div></section>
<section class="section" style="padding-top:20px"><div class="wrap"><span class="eyebrow">casos de éxito</span><h2>Confianza que <em>rinde frutos.</em></h2><p class="lead">Empresas de diferentes sectores confían en emdecob para optimizar sus procesos, fortalecer su cartera y mejorar la experiencia de sus clientes.</p><ul class="cli-list">{cli}</ul></div></section>
'''+cta_final()+footer()
    write('/portafolio/',h)

# ============================ LEGAL / 404 ============================
def legal(slug,title,body):
    h=head("/%s/"%slug,title+" · emdecob","Documento legal de emdecob.",[crumbs([("Inicio","/"),(title,"/%s/"%slug)])],og="foto-torre-corporativa")+header('')
    h+=f'<section class="section" style="padding-top:150px"><div class="wrap" style="max-width:820px"><span class="eyebrow">legal</span><h1>{title}</h1><p class="lead" style="margin:16px 0 24px">Vigencia: noviembre de 2026.</p><div style="display:grid;gap:16px">{body}</div></div></section>'+footer()
    write('/%s/'%slug,h)

def notfound():
    h=head("/404.html","Página no encontrada · emdecob","La página que busca no existe. Vuelva al inicio de emdecob.",noindex=True)+header('')
    h+=f'''<section class="section" style="padding-top:150px"><div class="wrap">{eddy_block("eddy-saludo-izq","Eddy, mascota de emdecob","no encontramos esa página","Pero Eddy le ayuda a volver: vaya al inicio, revise nuestros servicios o escríbanos.","/","ir al inicio")}</div></section>'''+footer()
    open(os.path.join(ROOT,'404.html'),'w',encoding='utf-8').write(brandfix(h))
