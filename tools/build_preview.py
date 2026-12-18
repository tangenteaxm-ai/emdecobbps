# -*- coding: utf-8 -*-
"""Genera una carpeta con rutas relativas y assets al lado, para la vista previa publicada (artefacto)."""
import os, re, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=sys.argv[1]
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT)
SKIP={'abrir-local','tools','assets','.git','node_modules'}
shutil.copytree(os.path.join(ROOT,'assets'),os.path.join(OUT,'assets'))
for f in ('favicon.ico','site.webmanifest'): shutil.copy(os.path.join(ROOT,f),OUT)
n=0
for dp,dirs,fs in os.walk(ROOT):
    dirs[:]=[d for d in dirs if d not in SKIP]
    for f in fs:
        if not f.endswith('.html'): continue
        src=os.path.join(dp,f); rel=os.path.relpath(src,ROOT)
        d=len(rel.split(os.sep))-1; pre='../'*d or './'
        s=open(src,encoding='utf-8').read()
        def fix(m):
            attr,path=m.group(1),m.group(2)
            m2=re.match(r'^/([^?#]*)(.*)$',path); base,rest=m2.group(1),m2.group(2)
            if base.startswith('assets/') or base in('favicon.ico','site.webmanifest'): return f'{attr}="{pre}{base}{rest}"'
            base='index.html' if base=='' else (base+'index.html' if base.endswith('/') else base)
            return f'{attr}="{pre}{base}{rest}"'
        s=re.sub(r'(href|src|poster)="(/[^"]*)"',fix,s)
        dst=os.path.join(OUT,rel); os.makedirs(os.path.dirname(dst),exist_ok=True)
        open(dst,'w',encoding='utf-8').write(s); n+=1
print(n,'páginas')
