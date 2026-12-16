# HolosCoreOps: capacitación en video

Un solo sitio estático con todas las series de capacitación de HolosCoreOps. La carpeta `sitio/` es lo que se publica.

```
sitio/
├── index.html        Inicio: una tarjeta por serie
├── _headers          No indexar, caché de los videos
├── robots.txt
├── clinica/          Capacitación clínica (7 videos)
└── financiera/       Capacitación financiera (4 videos)
```

Cada serie es una carpeta con su propia página (`index.html` + `catalogo.js`), sus MP4 y sus subtítulos. Una serie nueva
(otro giro de negocio) es una carpeta más: aparece sola en el inicio.

La aplicación enlaza a cada serie desde `angular/src/assets/appconfig*.json` (clave `helpLinks`), con el formato
`<sitio>/<serie>/#video-N`. Si cambia el nombre del sitio, hay que cambiar esa dirección en la aplicación.

## Publicidad

- `sitio/publicidad/`: videos, afiches por giro (`afiches/`) y el Word de volantes para imprimir (`volantes/`, dos por
  hoja A4). Todo lo de `sitio/` queda público al publicar.
- `herramientas/volantes/generar.py`: regenera el Word. No se publica.

## Publicación en Cloudflare Pages

Un único proyecto de Cloudflare Pages:

- **Proyecto:** `holos-capacitacion` (`https://holos-capacitacion.pages.dev`), conectado a este repositorio de GitHub.
- **Rama de producción:** `main`. **Comando de compilación:** vacío. **Directorio de salida:** `sitio`.
- **Tamaño máximo por archivo:** 25 MiB (hoy el video más pesado ronda los 13 MB).

Cloudflare publica solo al recibir el push a `main`, como hacía Netlify. Los despliegues y sus registros están en el panel
(Workers y Pages → `holos-capacitacion` → Deployments).

El proyecto anterior, `holoscoreops-capacitacion` (subida directa, sin Git), quedó sin uso: se puede borrar desde el panel.

## Cómo se actualizan los videos

La carpeta `sitio/` se **genera**: no se editan sus archivos a mano. El origen de los videos, los subtítulos y los
catálogos está en el repositorio principal `HolosCoreOps` (`docs/manuales/videos/`). Desde la raíz de ese repositorio:

```powershell
node scripts/prepare-training-site.mjs --todas --salida ..\HolosCoreOps-capacitacion\sitio
```

El script copia solo lo que cada catálogo marca como disponible, reemplaza las carpetas de las series y regenera el
inicio, `_headers` y `robots.txt`. Después, aquí:

```powershell
git status          # revisar qué videos cambiaron
git add -A
git commit -m "Actualiza videos de <serie>"
git push
```

Cloudflare Pages publica solo al recibir el push.

Los MP4 son archivos binarios: cada versión nueva queda guardada en el historial para siempre. Conviene regrabar
y hacer commit solo cuando el video realmente cambió.

## Privacidad

El sitio lleva `X-Robots-Tag: noindex` y `robots.txt` con `Disallow: /`, pero **no tiene contraseña**: cualquiera con
la dirección puede verlo. Los videos muestran datos de demostración; revisar que sigan siéndolo antes de publicar.
Este repositorio debe ser **privado**.
