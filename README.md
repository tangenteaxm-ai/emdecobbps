# emdecob · sitio web (HTML/CSS/JS estático)

Sitio estático listo para GitHub → Vercel → (migración a WordPress).

## Estructura
- `index.html`, `servicios/`, `emdata/`, `nosotros/`, `blog/` (+6 artículos), `contacto/`, `portafolio/`, legales y `404.html`
- `assets/css/styles.css` · `assets/js/main.js` (scroll reveal con `IntersectionObserver`, hero animado, tabs, portafolio, logo del footer)
- `assets/img/` imágenes (nombres descriptivos), `assets/video/` video del manifiesto (960×540), `assets/icons/` favicon/cursor
- `tools/` generador en Python: edite `tools/common.py` (datos de la empresa) o `tools/pages_*.py` (contenido) y ejecute `python3 tools/build.py`
- SEO/GEO: `sitemap.xml`, `robots.txt`, `llms.txt`, JSON‑LD (Organization, LocalBusiness, WebSite, BreadcrumbList, FAQPage, VideoObject, Article), meta `keywords`, `geo.*`, `hreflang`

## Vista local
**Doble clic:** abra `abrir-local/index.html` (copia con rutas relativas; usa los `assets/` de la raíz, no los mueva). Los HTML de la raíz usan rutas absolutas `/assets/...` y solo funcionan en un servidor (Vercel o el comando de abajo).

```bash
python3 -m http.server 8000   # abrir http://localhost:8000
```
(Para el despliegue use los HTML de la raíz; `abrir-local/` es solo para revisar en el equipo.)

## GitHub + Vercel
```bash
git init && git add . && git commit -m "emdecob web"
git branch -M main && git remote add origin <URL_DEL_REPO> && git push -u origin main
```
En Vercel: *Add New → Project → Import* el repo. Framework: **Other**; sin build command; output directory: raíz. `vercel.json` ya incluye redirects 301 y headers.

## Pendientes por confirmar (en `tools/common.py`)
URL de YouTube; fotos reales del equipo (hoy son fotos de referencia, y Juan José y Paul comparten una); video real del manifiesto (reemplazar `assets/video/manifiesto-emdecob-960x540.mp4`); textos legales revisados por jurídico; imágenes reales (hoy son fotos de la placa de fotografía del manual, como colocación); formularios (hoy de demostración → conectar a Resend/Formspree/WordPress).
Tras editar: `python3 tools/build.py`.

## Hacia WordPress
Opción A (recomendada): tema a medida o *Bricks/Elementor* usando `assets/css/styles.css` y `assets/js/main.js` y copiando el HTML de cada `<main>`. Opción B: plugin de importación de HTML estático. Mantener las mismas URLs y los redirects 301 de `vercel.json` (en WP: plugin Redirection). Fuentes: Sora + Manrope (Google Fonts; idealmente autoalojar en WOFF2).
