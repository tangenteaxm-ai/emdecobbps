# -*- coding: utf-8 -*-
import json
# (inicio, fin, texto) en segundos — ritmo de locución pausada, voz femenina
CAPS=[
(0.8,4.2,"Hagamos que las cosas sucedan."),
(5.4,8.8,"Nadie nos busca cuando todo marcha perfecto."),
(9.2,12.0,"Nos llaman cuando las cosas se complican:"),
(12.2,14.4,"cuando los datos no encajan,"),
(14.6,16.6,"los procesos se vuelven pesados"),
(16.8,18.8,"y las cuentas no se cobran."),
(19.4,21.4,"Ahí es donde entramos nosotros."),
(21.8,24.0,"Simplificamos lo complejo,"),
(24.2,26.8,"hacemos que la información hable"),
(27.0,28.9,"y protegemos cada una de sus decisiones"),
(29.0,31.0,"con un respaldo ágil, corporativo y humano."),
(31.6,33.0,"¿Nuestro secreto?"),
(33.3,35.1,"Detrás de cada llamada, de cada contrato,"),
(35.2,37.3,"de cada defensa y de cada cobro,"),
(37.6,39.3,"hay una fórmula sencilla:"),
(39.5,42.1,"datos para entender el problema"),
(42.3,44.3,"y personas para resolverlo."),
(44.9,46.6,"Porque la tecnología nos guía,"),
(46.8,49.0,"pero la empatía es la que verdaderamente conecta."),
(49.6,53.2,"Al final, recuperar para conectar no es solo lo que hacemos:"),
(53.4,55.2,"es recuperar lo esencial."),
(55.8,57.8,"El verdadero valor de nuestro trabajo"),
(57.9,60.8,"no se mide en lo difícil que sea el proceso,"),
(61.0,64.8,"sino en la tranquilidad que le devolvemos a su empresa."),
(66.0,69.0,"Somos Emdecob BPS"),
]
SCENES=[0,5.0,19.0,31.0,49.2,65.4,75.0]   # inicios de escena; el último es el fin
def ts(t,vtt=False):
    h=int(t//3600); m=int(t%3600//60); s=t%60
    return "%02d:%02d:%06.3f"%(h,m,s) if vtt else ("%02d:%02d:%06.3f"%(h,m,s)).replace('.',',')
if __name__=="__main__":
    json.dump(dict(caps=CAPS,scenes=SCENES),open('timeline.json','w'),ensure_ascii=False)
    open('manifiesto.vtt','w').write("WEBVTT\n\n"+"".join("%d\n%s --> %s\n%s\n\n"%(i+1,ts(a,1),ts(b,1),x) for i,(a,b,x) in enumerate(CAPS)))
    open('manifiesto.srt','w').write("".join("%d\n%s --> %s\n%s\n\n"%(i+1,ts(a),ts(b),x) for i,(a,b,x) in enumerate(CAPS)))
    print("ok",len(CAPS))
