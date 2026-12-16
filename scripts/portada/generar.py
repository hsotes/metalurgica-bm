# -*- coding: utf-8 -*-
"""Genera la portada de un apunte en formato revista cientifica.

    python scripts/portada/generar.py _programadas/2026-09-02_1100

Lee el titulo y la fecha del frontmatter del .md de la carpeta. El codigo y los
dos fragmentos salen de la tabla APUNTES, indexada por slug. Si en la carpeta
hay una imagen que no se llame portada.*, se usa como figura a la derecha con
un fundido hacia el azul de marca; si no hay ninguna, la portada sale
tipografica.

Paleta leida de src/styles/global.css: azul petroleo de fondo, celeste de
marca, y el verde lima --color-accent SOLO como adorno.
"""
import io
import os
import re
import sys
from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LOGO = os.path.join(RAIZ, "public", "logos", "logo-blanco.png")

W, H = 1200, 630
AZUL_TOP = (15, 51, 71)    # --color-primary-dark  #0f3347
AZUL_BOT = (26, 77, 109)   # --color-primary       #1a4d6d
CELESTE = (117, 170, 219)  # celeste de marca      #75AADB
LIMA = (154, 205, 50)      # --color-accent        #9acd32  solo adorno
BLANCO = (255, 255, 255)
GRIS = (198, 214, 228)
IMG_EXT = (".jpg", ".jpeg", ".png", ".webp")

F = "C:/Windows/Fonts/"
serif_bold = lambda s: ImageFont.truetype(F + "georgiab.ttf", s)
serif_ital = lambda s: ImageFont.truetype(F + "georgiai.ttf", s)
sans = lambda s: ImageFont.truetype(F + "segoeui.ttf", s)
sans_bold = lambda s: ImageFont.truetype(F + "segoeuib.ttf", s)

SHELTERS = u"Shelters y recintos para equipamiento crítico"
MODULAR = u"Construcción modular"
SISTEMAS = u"Sistemas compatibles con la estructura metálica"
PARRILLAS = u"Arquitectura y metal a la vista"
SUPERFICIES = u"Tratamiento de superficies"

# Los fragmentos son TEXTUALES del articulo: se verifican antes de dibujar.
APUNTES = {
    "placa-base-de-columna-empotramiento-o-articulacion": (
        "ARQ-APU-015", SISTEMAS, [
            u"Lo que se decide en ese símbolo no queda en la estructura metálica.",
            u"Ninguna de las dos opciones es mejor en abstracto.",
        ]),
    "shelter-antivandalico-que-significa-una-clase-de-resistencia": (
        "TBEX-APU-018", SHELTERS, [
            u"La palabra describe una intención, no un requisito.",
            u"La clase la define el punto más débil, no el más visible.",
        ]),
    "cantos-soldaduras-y-bulones-donde-el-esquema-falla-primero": (
        "SUP-APU-005", SUPERFICIES, [
            u"Pero la estructura no es solo paño, y en esos lugares la misma pintura no se comporta igual.",
            u"una película más delgada justo donde el acero está más expuesto.",
        ]),
    "carga-de-nieve-sobre-un-shelter-en-cordillera": (
        "TBEX-APU-019", SHELTERS, [
            u"Falla el invierno en que nieva como dicen los registros.",
            u"en alta cordillera, el valor de la norma es un piso, no un dato.",
        ]),
    "el-techo-que-no-se-cae-lo-que-calcula-la-norma": (
        "ARQ-APU-018", SISTEMAS, [
            u"Prueba que no fue exigido.",
            u"Es más barato, mientras el viento lo permita.",
        ]),
    "hartford-1978-la-estructura-espacial-y-el-pandeo-que-el-modelo-no-vio": (
        "ARQ-APU-019", SISTEMAS, [
            u"Lo que estaba mal era el modelo que se le había dado al programa",
            u"Es la estructura diciendo que no es la que se calculó.",
        ]),
    "boise-2024-la-estabilidad-de-una-nave-durante-el-montaje": (
        "ARQ-APU-020", SISTEMAS, [
            u"Un pórtico colgado de la grúa no está montado",
            u"la estructura no es estable en el estado en que está.",
        ]),
    "e-house-en-planta-siderurgica-polvo-conductivo": (
        "TBEX-APU-020", SHELTERS, [
            u"la norma verifica la protección con talco, un polvo que no conduce.",
            u"La sala no falla el día en que entra el polvo.",
        ]),
    "panel-sandwich-en-el-modelo-estructural-cuando-colabora-como-diafragma": (
        "ARQ-APU-017", SISTEMAS, [
            u"La pregunta no es si colabora.",
            u"El límite del cerramiento se superaba, y el pórtico no tenía ningún problema.",
        ]),
    "categoria-de-riesgo-iv-que-le-exige-a-un-shelter": (
        "TBEX-APU-021", SHELTERS, [
            u"Lo que cambia es todo lo demás.",
            u"Lo hace adentro, en lo que nadie ancló.",
        ]),
    "marquesinas-metalicas-en-voladizo-el-viento-que-levanta": (
        "ARQ-APU-016", PARRILLAS, [
            u"Un cable o una barra delgada no resisten compresión.",
            u"la estructura estaba bien calculada y el anclaje que se colocó no era el calculado.",
        ]),
    "pasarelas-metalicas-la-vibracion-que-se-siente-al-caminar": (
        "ARQ-APU-014", PARRILLAS, [
            u"El problema no es la carga, sino su ritmo.",
            u"El Millennium Bridge no tenía un problema de resistencia.",
        ]),
    "galvanizado-en-caliente-el-espesor-de-zinc-lo-define-el-acero": (
        "SUP-APU-004", SUPERFICIES, [
            u"El espesor no se aplica: resulta.",
            u"Más zinc no es siempre mejor zinc.",
        ]),
    "viga-carril-de-puente-grua-lo-que-el-puente-exige-a-la-nave": (
        "ARQ-APU-013", SISTEMAS, [
            u"Y pasa por los mismos puntos miles de veces.",
            u"En una nave con puente grúa, el pórtico deja de ser el protagonista.",
        ]),
    "izaje-de-un-shelter-puntos-de-izaje-y-angulo-de-eslinga": (
        "TBEX-APU-017", SHELTERS, [
            u"Pero el cáncamo rara vez es lo que falla.",
            u"lo único que queda por decidir es el largo de las eslingas.",
        ]),
    "extincion-por-agente-limpio-en-un-shelter-la-hermeticidad-del-recinto": (
        "TBEX-APU-016", SHELTERS, [
            u"El cilindro aporta el agente; la envolvente decide si el agente se queda.",
            u"La hermeticidad no se declara: se mide.",
        ]),
    "espesor-de-pintura-como-se-mide-y-que-significa-el-valor-del-pliego": (
        "SUP-APU-003", SUPERFICIES, [
            u"Está pidiendo algo más preciso que eso.",
            u"El micrón que importa es el que está donde la pintura más cuesta quedarse.",
        ]),
    "galibo-de-transporte-cuando-un-shelter-deja-de-ser-carga-comun": (
        "TBEX-APU-014", SHELTERS, [
            u"Arranca en la ley de tránsito.",
            u"El permiso habilita; la ruta decide.",
        ]),
    "arriostramientos-el-sistema-que-hace-estable-a-una-nave": (
        "ARQ-APU-011", SISTEMAS, [
            u"puede caer como fichas de dominó.",
            u"ese sistema solo existe cuando está completo y tenso.",
        ]),
    "condensacion-en-un-shelter-punto-de-rocio-y-puentes-termicos": (
        "TBEX-APU-015", SHELTERS, [
            u"Es dónde, y de qué lado de la aislación.",
            u"Un paño de panel bien aislado no condensa.",
        ]),
    "vidrio-sobre-estructura-metalica-lo-que-el-vidrio-exige-al-acero": (
        "ARQ-APU-012", PARRILLAS, [
            u"El vidrio es frágil: no tiene reserva plástica, no redistribuye y no avisa.",
            u"El acero puede resolver casi cualquier geometría.",
        ]),
    "puente-de-la-mujer-ingenieria-de-un-puente-giratorio": (
        "INS-ART-005", PARRILLAS, [
            u"Lo que no se ve a simple vista es que esa escultura se mueve.",
            u"Equilibrado, el mecanismo solo tiene que hacerlo girar.",
        ]),
    "pintar-sobre-galvanizado-arenado-de-barrido-y-sistema-duplex": (
        "SUP-APU-002", SUPERFICIES, [
            u"Las dos se protegen mutuamente.",
            u"Se resuelve con números: cuánto zinc se va, qué perfil queda y cuándo llega la pintura.",
        ]),
    "autonomia-banco-de-baterias-peso-volumen-shelter": (
        "TBEX-APU-009", SHELTERS, [
            u"Y el peso no incluye el rack.",
            u"Pasar de cuatro a ocho horas no es un cambio de baterías: es otro piso.",
        ]),
    "correas-de-cubierta-costo-del-techo": (
        "ARQ-APU-009", SISTEMAS, [
            u"La correa, liviana y optimizada, es el elemento con menos reserva de toda la estructura.",
            u"Ahí está el equilibrio de toda nave.",
        ]),
    "chapa-perforada-en-fachada-vacio-y-viento": (
        "ARQ-APU-010", PARRILLAS, [
            u"Con un 30 % de vacío, la diferencia con la maciza es casi despreciable.",
            u"La cámara de aire no siempre ayuda",
        ]),
    "redundancia-n-mas-1-climatizacion-shelter": (
        "TBEX-APU-013", SHELTERS, [
            u"Dos equipos que juntos cubren la carga, pero no por separado, no son redundantes: son un equipo partido en dos.",
            u"El técnico llega después, a reparar, no a salvar.",
        ]),
    "eiffel-en-sudamerica-hierro-prefabricado": (
        "INS-ART-004", PARRILLAS, [
            u"Mil setecientos bultos convertidos en una iglesia, al otro lado de un continente.",
            u"Con el tiempo, el nombre más famoso se quedó con todas.",
        ]),
    "steel-framing-como-cerramiento-sobre-estructura-principal": (
        "ARQ-APU-007", SISTEMAS, [
            u"Es un sistema que comparte material con la estructura y nada más.",
            u"Se parecen en la forma y no son lo mismo.",
        ]),
    "shelters-en-ambiente-marino-esquema-de-proteccion": (
        "TBEX-APU-012", SHELTERS, [
            u"Lo que cambia es el aire.",
            u"La categoría se define por el sitio, no por el mapa.",
        ]),
    "barandas-carga-horizontal-y-anclaje-del-poste": (
        "ARQ-APU-008", PARRILLAS, [
            u"Lo que decide es la base.",
            u"Una baranda que se mueve nueve centímetros puede cumplir y no convence a nadie.",
        ]),
    "acero-corten-el-oxido-como-estetica": (
        "ARQ-ART-006", PARRILLAS, [
            u"El material funciona en un ambiente, no en todos.",
            u"En chapa fina, deja un agujero.",
        ]),
    "grado-de-proteccion-ip-de-un-shelter": (
        "TBEX-APU-011", SHELTERS, [
            u"El código IP habla de dos cosas, sólidos y agua, y de nada más.",
            u"El eslabón más débil de la cadena.",
        ]),
    "preparacion-de-superficie-grado-de-limpieza-y-perfil-de-rugosidad": (
        "SUP-APU-001", SUPERFICIES, [
            u"Un acero puede estar perfectamente limpio y no servir para pintar.",
            u"Los dos extremos fallan, por razones distintas.",
        ]),
    "escaleras-metalicas-pedada-alzada-y-calculo-de-la-zanca": (
        "ARQ-APU-006", PARRILLAS, [
            u"El pie no mide: repite la trayectoria que aprendió en los escalones anteriores.",
            u"La resistencia sobra; lo que falta es rigidez y masa.",
        ]),
    "monumentos-de-acero-inoxidable": (
        "ARQ-ART-007", PARRILLAS, [
            u"Es el experimento de durabilidad más largo que tiene el material, y salió bien.",
            u"El acero inoxidable perdona poco y devuelve mucho.",
        ]),
    "losas-alveolares-sobre-portico-metalico": (
        "ARQ-APU-005", SISTEMAS, [
            u"Una planta de placas apoyadas y sueltas no transmite el viento.",
            u"El problema es transitorio, pero en la etapa transitoria es donde la viga está más expuesta.",
        ]),
    "conectores-de-corte-seccion-mixta": (
        "ARQ-APU-003", SISTEMAS, [
            u"Una losa de hormigón apoyada sobre una viga de acero no forma una sección mixta.",
            u"Todo eso descansa sobre unos pocos pernos por metro de viga.",
        ]),
    "columnas-cft-seccion-mixta-acero-hormigon": (
        "ARQ-APU-004", SISTEMAS, [
            u"Un tubo relleno solo puede hacerlo hacia afuera, porque hacia adentro está el núcleo.",
            u"El acero cede capacidad propia para que el hormigón gane más.",
        ]),
    "embudo-de-una-parrilla-tiro-altura-humo": (
        "GRI-APU-001", PARRILLAS, [
            u"El embudo no es una tapa con un caño.",
            u"Agrandar la chimenea no es una solución genérica al humo.",
        ]),
    "disipacion-interna-equipos-aire-acondicionado-shelter": (
        "TBEX-APU-001", SHELTERS, [
            u"Prácticamente toda la energía eléctrica que entra termina convertida en calor dentro del volumen.",
            u"Un equipo sobrado no se detecta nunca, y ese es el problema.",
        ]),
    "union-portico-metalico-elemento-de-madera": (
        "ARQ-APU-001", SISTEMAS, [
            u"El problema no está en ninguno de los dos: está en el punto donde se tocan.",
            u"El acero de un pasador tiene una resistencia holgada.",
        ]),
    "chapa-colaborante-sobre-estructura-metalica": (
        "ARQ-APU-002", SISTEMAS, [
            u"La capacidad de una losa mixta rara vez la define la flexión.",
            u"Un mismo perno, en la misma viga, puede valer un 40 % menos solo por la orientación de la chapa.",
        ]),
    "resistencia-puesta-a-tierra-shelter-terreno-5-ohm": (
        "TBEX-APU-002", SHELTERS, [
            u"La resistencia de un sistema de puesta a tierra no la define el electrodo: la define el terreno.",
            u"El electrodo es apenas la interfaz.",
        ]),
    "acciones-de-viento-sobre-un-shelter-localidad-exacta": (
        "TBEX-APU-003", SHELTERS, [
            u"Un shelter rara vez está protegido por su entorno.",
            u"El cálculo de viento de un shelter es corto. Lo largo es conseguir las tres entradas.",
        ]),
    "pleno-bajo-piso-tecnico-cables-y-aire": (
        "TBEX-APU-004", SHELTERS, [
            u"Sirve para las dos cosas. Lo que no siempre se advierte es que no sirve para las dos cosas al mismo tiempo.",
            u"Los dos usos piden lo contrario del mismo volumen.",
        ]),
    "aislacion-incombustible-shelters-requisito-no-termico": (
        "TBEX-APU-005", SHELTERS, [
            u"Un material autoextinguible deja de arder cuando se retira la fuente; un material A1 nunca empieza.",
            u"Se están respondiendo dos preguntas distintas.",
        ]),
    "profundidad-del-rack-define-el-ancho-interior-del-shelter": (
        "TBEX-APU-006", SHELTERS, [
            u"La huella de una sala técnica no se define desde afuera hacia adentro.",
            u"Ninguno de esos pasos es evitable sin renunciar al primero.",
        ]),
    "oficinas-modulares-campamento-maquinaria-pesada": (
        "MOD-GUIA-004", MODULAR, [
            u"Es una estructura que trabaja más en el camión que en el sitio.",
            u"Un módulo climatizado sin control de presión termina succionando polvo por cada rendija cada vez que se abre una puerta.",
        ]),
    "ventilacion-recinto-baterias-hidrogeno-renovaciones": (
        "TBEX-APU-007", SHELTERS, [
            u"La válvula existe justamente porque hay algo que tiene que salir.",
            u"Puede mantener la temperatura perfecta mientras la concentración de hidrógeno sube sin que nada lo impida.",
        ]),
    "anclaje-shelter-reacciones-frontera-fundacion": (
        "TBEX-APU-008", SHELTERS, [
            u"Esa frontera no se resuelve con un bulón.",
            u"La fricción desaparece exactamente en el instante en que se la necesita.",
        ]),
}


def buscar_fondo(carpeta):
    """Imagen de fondo de la portada.

    Se busca primero en <carpeta>/_fuentes/fondo.*  El publicador no mira
    subcarpetas, asi que el original de alta resolucion queda disponible para
    regenerar la portada sin terminar publicado como imagen suelta del articulo.
    """
    for base in (os.path.join(carpeta, "_fuentes"), carpeta):
        if not os.path.isdir(base):
            continue
        for f in sorted(os.listdir(base)):
            if os.path.splitext(f.lower())[0] == "fondo" and f.lower().endswith(IMG_EXT):
                return os.path.join(base, f)
    return None


def frontmatter(ruta):
    texto = io.open(ruta, encoding="utf-8").read()
    bloque = re.match(r"^---\r?\n(.*?)\r?\n---", texto, re.S)
    if not bloque:
        raise SystemExit("El .md no tiene frontmatter valido: " + ruta)
    campos = {}
    for linea in bloque.group(1).split("\n"):
        kv = re.match(r"^(\w+):\s*(.*)$", linea)
        if kv:
            campos[kv.group(1)] = kv.group(2).strip().strip('"').strip("'")
    return campos, texto


def envolver(draw, texto, fuente, ancho):
    lineas, actual = [], ""
    for palabra in texto.split():
        prueba = (actual + " " + palabra).strip()
        if draw.textlength(prueba, font=fuente) <= ancho:
            actual = prueba
        else:
            if actual:
                lineas.append(actual)
            actual = palabra
    if actual:
        lineas.append(actual)
    return lineas


def letterspace(draw, xy, texto, fuente, fill, sp=2.2):
    x, y = xy
    for ch in texto:
        draw.text((x, y), ch, font=fuente, fill=fill)
        x += draw.textlength(ch, font=fuente) + sp
    return x


def rombo(draw, cx, cy, r, fill=None, borde=None, grosor=2):
    puntos = [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)]
    draw.polygon(puntos, fill=fill, outline=borde, width=grosor)


def generar(carpeta):
    carpeta = os.path.join(RAIZ, carpeta) if not os.path.isabs(carpeta) else carpeta
    archivos = os.listdir(carpeta)

    mds = [f for f in archivos if f.endswith(".md")]
    if len(mds) != 1:
        raise SystemExit("La carpeta debe tener exactamente un .md")
    slug = os.path.splitext(mds[0])[0]
    if slug not in APUNTES:
        raise SystemExit("Sin entrada en la tabla APUNTES para el slug: " + slug)
    codigo, subseccion, fragmentos = APUNTES[slug]

    fm, cuerpo = frontmatter(os.path.join(carpeta, mds[0]))
    titulo = fm["title"]

    # Los fragmentos tienen que estar en el articulo, palabra por palabra.
    for frag in fragmentos:
        if frag not in cuerpo:
            raise SystemExit("Fragmento NO textual en %s:\n  %s" % (mds[0], frag))

    anio, mes, dia = fm["date"].split("-")
    cabecera_fecha = u"%s   ·   %s · %s · %s" % (codigo, dia, mes, anio)

    fondo = buscar_fondo(carpeta)

    # ------------------------------------------------------------ fondo
    lienzo = Image.new("RGB", (W, H), AZUL_TOP)
    d = ImageDraw.Draw(lienzo)
    for y in range(H):
        t = y / float(H - 1)
        d.line([(0, y), (W, y)],
               fill=tuple(int(AZUL_TOP[i] + (AZUL_BOT[i] - AZUL_TOP[i]) * t) for i in range(3)))

    if fondo:
        # Imagen a sangre: ocupa la portada entera, recortada al centro.
        foto = Image.open(fondo).convert("RGB")
        r_dest, r_foto = W / float(H), foto.width / float(foto.height)
        if r_foto > r_dest:
            nw = int(foto.height * r_dest)
            foto = foto.crop(((foto.width - nw) // 2, 0, (foto.width + nw) // 2, foto.height))
        else:
            nh = int(foto.width / r_dest)
            foto = foto.crop((0, (foto.height - nh) // 2, foto.width, (foto.height + nh) // 2))
        lienzo = foto.resize((W, H), Image.LANCZOS)

        # Tres velos encadenados para que el texto sea legible sobre la foto:
        # lateral desde la izquierda, banda de cabecera y banda de pie.
        def velar(base, pintar):
            capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            pintar(ImageDraw.Draw(capa))
            return Image.alpha_composite(base.convert("RGBA"), capa).convert("RGB")

        def lateral(cd):
            for x in range(W):
                a = int(236 * (1 - x / float(W - 1)) ** 1.25)
                cd.line([(x, 0), (x, H)], fill=AZUL_TOP + (a,))

        def cabecera(cd):
            for y in range(0, 200):
                cd.line([(0, y), (W, y)], fill=AZUL_TOP + (int(165 * (1 - y / 200.0) ** 1.2),))

        def pie(cd):
            for y in range(H - 110, H):
                t = (y - (H - 110)) / 110.0
                cd.line([(0, y), (W, y)], fill=AZUL_TOP + (int(165 * t ** 1.2),))

        for capa in (lateral, cabecera, pie):
            lienzo = velar(lienzo, capa)
        d = ImageDraw.Draw(lienzo)
        ANCHO = 620
    else:
        # Sin foto: motivo tipografico. Pauta de filetes finos que se desvanece,
        # como la trama de una lamina tecnica.
        capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        cd = ImageDraw.Draw(capa)
        for i, yy in enumerate(range(150, H - 60, 26)):
            alpha = int(38 * (1 - i / 20.0))
            if alpha > 0:
                cd.line([(770, yy), (W - 60, yy)], fill=CELESTE + (alpha,), width=1)
        rombo(cd, 1010, 400, 120, borde=LIMA + (46,), grosor=2)
        rombo(cd, 1010, 400, 78, borde=CELESTE + (34,), grosor=2)
        lienzo = Image.alpha_composite(lienzo.convert("RGBA"), capa).convert("RGB")
        d = ImageDraw.Draw(lienzo)
        ANCHO = 700

    # ------------------------------------------------------- adornos lima
    d.rectangle([0, 0, 7, H], fill=LIMA)
    d.line([(0, 0), (W, 0)], fill=LIMA, width=3)

    X0 = 62

    # ------------------------------------------------------------ cabecera
    logo = Image.open(LOGO).convert("RGBA")
    logo_w = 152
    logo = logo.resize((logo_w, int(logo.height * logo_w / float(logo.width))), Image.LANCZOS)
    lienzo.paste(logo, (X0, 46), logo)
    d = ImageDraw.Draw(lienzo)

    xt = X0 + logo_w + 26
    d.line([(xt - 14, 54), (xt - 14, 46 + logo.height - 8)], fill=LIMA, width=2)
    letterspace(d, (xt, 56), u"APUNTES TÉCNICOS", sans_bold(15), CELESTE, 2.6)
    d.text((xt, 84), subseccion, font=sans(14), fill=GRIS)
    x_cod = letterspace(d, (xt, 112), cabecera_fecha, sans_bold(12), (132, 162, 192), 1.2)
    rombo(d, x_cod + 12, 118, 4, fill=LIMA)

    d.line([(X0, 176), (W - 46, 176)], fill=(58, 92, 130), width=1)
    d.line([(X0, 180), (X0 + 120, 180)], fill=LIMA, width=3)

    # ------------------------------------------------------------- titulo
    tam = 40
    while tam > 24:
        ft = serif_bold(tam)
        lineas_t = envolver(d, titulo, ft, ANCHO)
        if len(lineas_t) <= 3:
            break
        tam -= 1

    y = 224
    for ln in lineas_t:
        d.text((X0, y), ln, font=ft, fill=BLANCO)
        y += int(tam * 1.26)

    # --------------------------------------------------------- fragmentos
    y += 26
    d.line([(X0, y), (X0 + 82, y)], fill=LIMA, width=4)
    y += 30

    ff = serif_ital(19)
    for frag in fragmentos:
        lineas_f = envolver(d, u"“%s”" % frag, ff, ANCHO - 30)
        alto = len(lineas_f) * 28
        d.line([(X0 + 2, y + 3), (X0 + 2, y + alto - 5)], fill=CELESTE, width=3)
        yy = y
        for ln in lineas_f:
            d.text((X0 + 24, yy), ln, font=ff, fill=GRIS)
            yy += 28
        y += alto + 22

    if y >= H - 70:
        raise SystemExit("Los fragmentos invaden el pie (y=%d). Acortarlos." % y)

    # ---------------------------------------------------------------- pie
    d.line([(X0, H - 52), (W - 46, H - 52)], fill=(52, 84, 120), width=1)
    rombo(d, X0 + 4, H - 30, 4, fill=LIMA)
    d.text((X0 + 18, H - 40), u"metalurgicabotomariani.com.ar", font=sans(13), fill=(140, 170, 200))

    salida = os.path.join(carpeta, "portada.jpg")
    lienzo.save(salida, "JPEG", quality=92, optimize=True)
    print("Portada: %s" % salida)
    print("  %s  |  titulo en %d lineas a %dpx  |  figura: %s"
          % (codigo, len(lineas_t), tam, os.path.basename(fondo) if fondo else "sin foto (tipografica)"))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Uso: python scripts/portada/generar.py <carpeta de _programadas>")
    generar(sys.argv[1])
