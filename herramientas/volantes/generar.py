# Volantes A5, dos por hoja A4 apaisada: HTML -> Chrome sin interfaz -> PNG a 300 dpi -> Word.
# Uso: python herramientas/volantes/generar.py [bn]   (bn = versión para imprimir en blanco y negro)
# Requisitos: segno, Pillow y python-docx.
# Toma el logo y los iconos del repo HolosCoreOps, que debe estar al lado de este (con pnpm install hecho).
import pathlib, subprocess, sys, tempfile

import segno
from PIL import Image, ImageDraw
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.shared import Mm, Pt

AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
SALIDA = RAIZ / "sitio/publicidad/volantes"  # solo el Word; lo intermedio va a una carpeta temporal
TEMPORAL = pathlib.Path(tempfile.mkdtemp(prefix="volantes-"))
ICONOS = RAIZ.parent / "HolosCoreOps/angular/node_modules/@fortawesome/fontawesome-free/svgs/solid"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
AFICHES = RAIZ / "sitio/publicidad/afiches"
OTROS = ["comercio-minorista", "veterinaria", "odontologia"]  # una hoja por cada uno
BN = "bn" in sys.argv[1:]
URL = "https://app.holoscoreops.tech/conoce-holos"  # la raíz lleva al inicio de sesión


def icono(nombre):
    svg = (ICONOS / f"{nombre}.svg").read_text(encoding="utf-8")
    return svg.replace("<svg ", '<svg fill="currentColor" ', 1)


def celdas(lista, clase):
    return "".join(f'<div class="{clase}">{icono(i)}<span>{t}</span></div>' for i, t in lista)


# El logo vigente de la app, sin copias aquí para que no se quede atrás.
logo = (RAIZ.parent / "HolosCoreOps/angular/src/assets/img/holos-mark.svg").read_text(encoding="utf-8")
qr = segno.make(URL, error="q").svg_inline(scale=10, border=2, omitsize=True)

html = f"""<!doctype html><html lang="es"><meta charset="utf-8"><style>
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ width: 874px; height: 1240px; padding: 48px 52px; background: #fff; color: #0d1f1e;
       font-family: 'Segoe UI', Arial, sans-serif; display: flex; flex-direction: column; justify-content: space-between; }}
.marca {{ display: flex; align-items: center; justify-content: center; gap: 16px; font-size: 46px; font-weight: 800; }}
.marca svg {{ width: 70px; height: 70px; }}
h1 {{ text-align: center; font-size: 66px; line-height: 1.04; font-weight: 900; letter-spacing: -1px; }}
.gratis {{ align-self: center; background: #005c5c; color: #fff; font-size: 44px; font-weight: 900; padding: 10px 40px; border-radius: 60px; }}
.fila {{ display: grid; gap: 18px; }}
.principal {{ grid-template-columns: repeat(2, 1fr); }}
.gran {{ border: 5px solid #005c5c; border-radius: 26px; padding: 26px 10px 18px; text-align: center; color: #005c5c; }}
.gran svg {{ height: 118px; width: 100%; }}
.gran span {{ display: block; margin-top: 10px; font-size: 32px; font-weight: 800; color: #0d1f1e; }}
.mas {{ grid-template-columns: repeat(4, 1fr); }}
.giros {{ grid-template-columns: repeat(6, 1fr); gap: 6px; border-top: 3px solid #cfdcda; border-bottom: 3px solid #cfdcda; padding: 18px 0; }}
.chico {{ text-align: center; color: #005c5c; }}
.chico svg {{ height: 54px; width: 100%; }}
.chico span {{ display: block; margin-top: 6px; font-size: 21px; font-weight: 700; color: #0d1f1e; }}
.giros .chico svg {{ height: 46px; }}
.giros .chico span {{ font-size: 18px; }}
.accion {{ display: flex; align-items: center; gap: 30px; }}
.qr {{ width: 250px; height: 250px; flex: none; }}
.qr svg {{ width: 100%; height: 100%; }}
.accion strong {{ display: block; font-size: 44px; line-height: 1.08; font-weight: 900; }}
.accion b {{ display: block; margin-top: 12px; font-size: 28px; color: #005c5c; }}
.accion em {{ display: block; margin-top: 22px; font-style: normal; font-size: 23px; border-bottom: 2px solid #0d1f1e; padding-bottom: 2px; }}
small {{ display: block; text-align: center; font-size: 17px; color: #394746; }}
</style><body>
<div class="marca">{logo}<span><span style="color:#052749">HolosCore</span><span style="color:#0aafb6">Ops</span></span></div>
<h1>Factura electrónica<br>e inventario</h1>
<div class="gratis">COMIENZA GRATIS</div>
<div class="fila principal">{celdas([("file-invoice-dollar", "Factura al SRI"), ("boxes-stacked", "Tu inventario")], "gran")}</div>
<div class="fila mas">{celdas([("cash-register", "Ventas"), ("wallet", "Caja"), ("calendar-check", "Citas"), ("chart-line", "Reportes")], "chico")}</div>
<div class="fila giros">{celdas([("store", "Tienda"), ("screwdriver-wrench", "Ferretería"), ("paw", "Veterinaria"), ("stethoscope", "Clínica"), ("tooth", "Dentista"), ("briefcase", "Servicios")], "chico")}</div>
<div class="accion"><div class="qr">{qr}</div>
<div><strong>Escanea y comienza</strong><b>app.holoscoreops.tech/conoce-holos</b><em>Contacto:</em></div></div>
<small>Gratis: plan Básico, sin tarjeta.<br>Otras funciones según plan y módulos. Las condiciones pueden cambiar.</small>
</body></html>"""

def capturar(codigo, nombre):
    """HTML de media hoja -> imagen A5 (148 x 210 mm a 300 dpi)."""
    pagina, captura = TEMPORAL / f"{nombre}.html", TEMPORAL / f"{nombre}.png"
    pagina.write_text(codigo, encoding="utf-8")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as perfil:
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={perfil}",
                        "--force-device-scale-factor=2", "--window-size=1000,1450", f"--screenshot={captura}",
                        pagina.as_uri()], check=True, timeout=120, capture_output=True)
    imagen = Image.open(captura).convert("RGB").crop((0, 0, 1748, 2480))
    imagen.save(captura, dpi=(300, 300))
    return imagen


volante = capturar(html, "volante")

# Hoja A4 apaisada con dos volantes iguales y la línea de corte al medio.
def hoja_a4(pieza, destino):
    hoja = Image.new("RGB", (3508, 2480), "white")
    hoja.paste(pieza, (0, 0))
    hoja.paste(pieza, (3508 - 1748, 0))
    linea = ImageDraw.Draw(hoja)
    for y in range(0, 2480, 60):
        linea.line([(1754, y), (1754, y + 30)], fill="#000000" if BN else "#8a9593", width=4)
    hoja.save(destino, dpi=(300, 300))
    return destino


ADEMAS = {
    "comercio-minorista": [("file-invoice-dollar", "Factura electrónica"), ("file-signature", "Cotizaciones"),
                           ("tags", "Listas de precios"), ("hand-holding-dollar", "Crédito a clientes"),
                           ("barcode", "Código de barras"), ("calculator", "Contabilidad")],
    "veterinaria": [("file-invoice-dollar", "Factura electrónica"), ("notes-medical", "Historial de la mascota"),
                    ("print", "Imprime indicaciones"), ("boxes-stacked", "Inventario"),
                    ("cash-register", "Caja"), ("calculator", "Contabilidad")],
    "odontologia": [("file-invoice-dollar", "Factura electrónica"), ("notes-medical", "Historia clínica"),
                    ("boxes-stacked", "Inventario de insumos"), ("cash-register", "Caja"),
                    ("cart-shopping", "Compras"), ("calculator", "Contabilidad")],
}


def volante_de_afiche(giro):
    """Afiche existente (4:5) + más funciones + QR, para que ocupe media hoja."""
    afiche = (AFICHES / f"holos-{giro}.png").as_uri()
    return capturar(f"""<!doctype html><html lang="es"><meta charset="utf-8"><style>
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ width: 874px; height: 1240px; padding: 18px 52px 24px; background: #fff; color: #062b4f;
       font-family: 'Segoe UI', Arial, sans-serif; display: flex; flex-direction: column; justify-content: space-between; align-items: center; }}
.afiche {{ height: 892px; }}
.mas {{ width: 100%; border-top: 3px solid #00b3ad; border-bottom: 3px solid #00b3ad; padding: 10px 0 12px; }}
h2 {{ text-align: center; font-size: 28px; font-weight: 900; margin-bottom: 8px; }}
.rejilla {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px 14px; }}
.item {{ display: flex; align-items: center; gap: 10px; font-size: 21px; font-weight: 700; line-height: 1.1; }}
.item svg {{ width: 42px; height: 38px; flex: none; color: #008f8a; }}
.accion {{ width: 100%; display: flex; align-items: center; gap: 28px; }}
.qr {{ width: 156px; height: 156px; flex: none; }}
.qr svg {{ width: 100%; height: 100%; }}
.accion strong {{ display: block; font-size: 46px; font-weight: 900; line-height: 1.1; }}
.accion b {{ display: block; font-size: 27px; color: #008f8a; }}
.accion small {{ display: block; margin-top: 6px; font-size: 17px; color: #394746; }}
</style><body>
<img class="afiche" src="{afiche}" alt="">
<div class="mas"><h2>Y además</h2><div class="rejilla">{celdas(ADEMAS[giro], "item")}</div></div>
<div class="accion"><div class="qr">{qr}</div><div><strong>COMIENZA GRATIS</strong><b>Escanea el código</b>
<small>Plan Básico, sin tarjeta. Funciones según plan y módulos. Las condiciones pueden cambiar.</small></div></div>
</body></html>""", f"volante-{giro}")


# Diseño para fotocopia: solo negro sobre blanco, sin fotos ni grises, pocos elementos y grandes.
# nombre: (franja, icono, titular, cuatro funciones, rótulo del pie, lista del pie)
BLANCO_Y_NEGRO = {
    "general": ("PARA TU NEGOCIO", "store", "Factura electrónica<br>e inventario",
                [("file-invoice-dollar", "Factura al SRI"), ("boxes-stacked", "Controla tu inventario"),
                 ("cash-register", "Registra ventas y caja"), ("chart-line", "Revisa tus reportes")],
                "Para", ["Tiendas", "Ferreterías", "Veterinarias", "Clínicas", "Odontología", "Servicios"]),
    "comercio-minorista": ("COMERCIO MINORISTA", "store", "Controla el mostrador<br>y el inventario",
                           [("cash-register", "Ventas en punto de venta"), ("boxes-stacked", "Existencias por producto"),
                            ("wallet", "Aperturas y cierres de caja"), ("truck", "Compras y proveedores")],
                           "Además", [t for _, t in ADEMAS["comercio-minorista"]]),
    "veterinaria": ("VETERINARIA", "paw", "Sigue la atención<br>de cada mascota",
                    [("users", "Tutores y mascotas"), ("calendar-check", "Citas y consultas"),
                     ("syringe", "Control de vacunas"), ("pills", "Desparasitaciones")],
                    "Además", [t for _, t in ADEMAS["veterinaria"]]),
    "odontologia": ("ODONTOLOGÍA", "tooth", "De la cita<br>al cobro",
                    [("calendar-check", "Citas por especialidad"), ("tooth", "Hallazgos en el odontograma"),
                     ("layer-group", "Planes de tratamiento"), ("file-invoice-dollar", "Factura los procedimientos")],
                    "Además", [t for _, t in ADEMAS["odontologia"]]),
}


def volante_bn(nombre, franja, simbolo, titular, funciones, rotulo, pie):
    marca = logo.replace("#052749", "#000000").replace("#0aafb6", "#000000")
    return capturar(f"""<!doctype html><html lang="es"><meta charset="utf-8"><style>
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ width: 874px; height: 1240px; padding: 40px 46px 30px; background: #fff; color: #000;
       font-family: 'Segoe UI', Arial, sans-serif; display: flex; flex-direction: column; justify-content: space-between; }}
.franja {{ display: flex; align-items: center; justify-content: center; gap: 22px; background: #000; color: #fff;
          height: 92px; font-size: 42px; font-weight: 900; letter-spacing: 1px; }}
.franja svg {{ width: 56px; height: 52px; }}
.marca {{ display: flex; align-items: center; justify-content: center; gap: 12px; font-size: 32px; font-weight: 800; }}
.marca svg {{ width: 48px; height: 48px; }}
h1 {{ text-align: center; font-size: 72px; line-height: 1.02; font-weight: 900; letter-spacing: -1.5px; }}
.lista {{ border-top: 6px solid #000; }}
.funcion {{ display: flex; align-items: center; gap: 28px; height: 96px; border-bottom: 3px solid #000; font-size: 40px; font-weight: 800; }}
.funcion svg {{ width: 64px; height: 56px; flex: none; }}
.pie {{ text-align: center; font-size: 25px; line-height: 1.35; font-weight: 600; }}
.accion {{ display: flex; align-items: center; gap: 24px; border: 6px solid #000; padding: 16px; }}
.qr {{ width: 260px; height: 260px; flex: none; }}
.qr svg {{ width: 100%; height: 100%; }}
.accion strong {{ display: block; font-size: 62px; line-height: 1; font-weight: 900; }}
.accion b {{ display: block; margin-top: 14px; font-size: 27px; }}
.accion span {{ display: block; margin-top: 4px; font-size: 22px; font-weight: 700; }}
.accion em {{ display: block; margin-top: 30px; font-style: normal; font-size: 22px; border-bottom: 3px solid #000; }}
small {{ display: block; text-align: center; font-size: 18px; }}
</style><body>
<div class="franja">{icono(simbolo)}<span>{franja}</span></div>
<div class="marca">{marca}<span>HolosCoreOps</span></div>
<h1>{titular}</h1>
<div class="lista">{celdas(funciones, "funcion")}</div>
<div class="pie"><strong>{rotulo}:</strong> {" · ".join(t.replace(" ", "&nbsp;") for t in pie)}</div>
<div class="accion"><div class="qr">{qr}</div><div><strong>COMIENZA<br>GRATIS</strong><b>Escanea el código</b>
<span>app.holoscoreops.tech/conoce-holos</span><em>Contacto:</em></div></div>
<small>Plan Básico, sin tarjeta. Funciones según plan y módulos. Las condiciones pueden cambiar.</small>
</body></html>""", f"bn-{nombre}")


if BN:
    hojas = [hoja_a4(volante_bn(n, *datos), TEMPORAL / f"hoja-{n}.png") for n, datos in BLANCO_Y_NEGRO.items()]
else:
    hojas = [hoja_a4(volante, TEMPORAL / "hoja-a4.png")]
    hojas += [hoja_a4(volante_de_afiche(g), TEMPORAL / f"hoja-{g}.png") for g in OTROS]

doc = Document()
seccion = doc.sections[0]
seccion.orientation = WD_ORIENT.LANDSCAPE
seccion.page_width, seccion.page_height = Mm(297), Mm(210)
for margen in ("top_margin", "bottom_margin", "left_margin", "right_margin", "header_distance", "footer_distance"):
    setattr(seccion, margen, Mm(3))
for numero, imagen in enumerate(hojas):
    parrafo = doc.add_paragraph()
    parrafo.alignment = 1  # centrado
    formato = parrafo.paragraph_format
    formato.space_before = formato.space_after = Pt(0)
    formato.line_spacing = 1.0
    formato.page_break_before = numero > 0
    parrafo.add_run().add_picture(str(imagen), width=Mm(282))  # holgura para que no salte de hoja
nombre = "Holos - volante blanco y negro.docx" if BN else "Holos - volante 2 por hoja.docx"
doc.save(SALIDA / nombre)
print("listo:", SALIDA / nombre, "| hojas:", TEMPORAL)
