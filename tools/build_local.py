# -*- coding: utf-8 -*-
"""Genera abrir-local/: copia de las páginas con rutas relativas para abrirlas con doble clic (file://).
Las imágenes, CSS y JS se siguen leyendo de assets/ (no se duplican)."""
import os, re, shutil
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,'abrir-local')
shutil.rmtree(OUT,ignore_errors=True)
SKIP={'abrir-local','tools','assets','.git','node_modules'}
n=0
for dp,dirs,fs in os.walk(ROOT):
    dirs[:]=[d for d in dirs if d not in SKIP]
    for f in fs:
        if not f.endswith('.html'): continue
        src=os.path.join(dp,f); rel=os.path.relpath(src,ROOT)
        d=len(rel.split(os.sep))-1            # profundidad de la página
        pre='../'*d; apre='../'*(d+1)         # assets quedan un nivel arriba
        s=open(src,encoding='utf-8').read()
        def fix(m):
            attr,path=m.group(1),m.group(2)
            if path.startswith('/assets/') or path in('/favicon.ico','/site.webmanifest'): return f'{attr}="{apre}{path[1:]}"'
            m2=re.match(r'^/([^?#]*)(.*)$',path); base,rest=m2.group(1),m2.group(2)
            base='index.html' if base=='' else (base+'index.html' if base.endswith('/') else base)
            return f'{attr}="{pre}{base}{rest}"'
        s=re.sub(r'(href|src|poster)="(/[^"]*)"',fix,s)
        dst=os.path.join(OUT,rel); os.makedirs(os.path.dirname(dst),exist_ok=True)
        open(dst,'w',encoding='utf-8').write(s); n+=1
print('abrir-local:',n,'páginas')
