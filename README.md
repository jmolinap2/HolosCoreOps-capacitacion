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

## Publicación en Cloudflare Pages

Un único proyecto de Cloudflare Pages:

- **Proyecto:** `holoscoreops-capacitacion` (`https://holoscoreops-capacitacion.pages.dev`)
- **Carpeta que se publica:** `sitio`
- **Tamaño máximo por archivo:** 25 MiB (hoy el video más pesado ronda los 13 MB).

Se publicó con subida directa (no está conectado a GitHub). Para publicar a mano, con un token de API de Cloudflare limitado
al permiso «Cloudflare Pages: Editar» (créalo en el panel y bórralo al terminar), desde la raíz de este repositorio:

```powershell
$env:CLOUDFLARE_API_TOKEN = "<token>"; $env:CLOUDFLARE_ACCOUNT_ID = "<id de la cuenta>"
pnpm dlx wrangler pages deploy sitio --project-name holoscoreops-capacitacion --branch main
```

`wrangler` deja un `wrangler.jsonc` y una carpeta `.wrangler/` en el repositorio: no se commitean (bórralos).

La publicación automática con cada push requiere conectar el proyecto al repositorio de GitHub desde el panel de Cloudflare
(un proyecto creado por subida directa no se convierte después: habría que crear otro proyecto conectado).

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

Después de subir, publica el sitio como se describe arriba (hoy no se publica solo con el push).

Los MP4 son archivos binarios: cada versión nueva queda guardada en el historial para siempre. Conviene regrabar
y hacer commit solo cuando el video realmente cambió.

## Privacidad

El sitio lleva `X-Robots-Tag: noindex` y `robots.txt` con `Disallow: /`, pero **no tiene contraseña**: cualquiera con
la dirección puede verlo. Los videos muestran datos de demostración; revisar que sigan siéndolo antes de publicar.
Este repositorio debe ser **privado**.
