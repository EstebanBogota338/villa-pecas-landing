# ROADMAP — Villa Pecas

> Documento de trabajo para el agente implementador. Léelo completo antes de tocar código.
> Cada tarea indica archivos, cambio exacto y criterio de aceptación. Si algo no está aquí,
> no se inventa: se anota en **§7 Datos pendientes** y se pregunta.

Última actualización: **ronda de redacción del dueño, 29/11/2026**. `main` = `5d22731`
(`fix/ronda-owner-1` ya mergeada y desplegada) y gate en **48/48**.

Fases 1 y 2 están completas salvo **un solo punto**: la tarea **2.3**, que dejó de ser
"un mapa estático bloqueado por assets" y pasa a ser **"Cómo llegar" con Waze en el
bloque de contacto**, en sustitución de una foto repetida.

**La decisión ya está tomada** (29/11/2026): se publica el punto exacto
`4.294732, -73.55911` (Plus Code `67P87CVR+V9`) y la regla de §0 cambió en consecuencia.
Falta elegir el mecanismo del mapa (§2.3.c), recibir dos datos (§2.3.e) e implementar.

**Siguiente: cerrar la Fase 2** (mergear la 2.3, que ya está implementada en
`feat/fase-2-3-como-llegar`) y luego la **Fase 3 en su parte posible**: reseñas, retoque
de las fotos del parqueadero y las acciones de la ficha de Google. Quedan **fuera por
decisión del dueño**: Instagram, RNT y la analítica (Fase 4, con el ID ya entregado pero
sin activar).

Modelo confirmado por el dueño: **casa completa** (exclusiva), con equivalente por
persona y negociación caso a caso para grupos menores de 22. **Sin mínimo de personas
ni de noches.**

Este documento sustituye la versión anterior. Los cambios de esa revisión están
listados en **§11**; el historial de ejecución, en **§12**.

---

## 0. Contexto fijo de negocio

**Reglas que no se cambian sin autorización explícita del dueño.**

| Regla | Valor |
| --- | --- |
| Precio publicado | **$1.320.000 COP por noche**, casa completa hasta 22 personas |
| Equivalencia | **$60.000 por persona** con las 22 plazas (aritmética, no tarifa) |
| Capacidad | **Hasta 22 personas** (7 habitaciones: 6 triples + 1 cuádruple con baño privado) |
| Mínimo de personas | **No existe** |
| Mínimo de noches | **No existe** |
| Modalidad | **Siempre la casa completa**, exclusiva para el grupo. No se alquilan habitaciones sueltas |
| Grupos de menos de 22 | **Precio negociable**, sin tarifa fija publicada |
| Temporada baja | Tarifas especiales, se negocian por WhatsApp |
| Ubicación pública | **Se publica el punto exacto**: `4.294732, -73.55911` · Plus Code `67P87CVR+V9`. Autorizado por el dueño el 29/11/2026 (§2.3.a) |
| Reseñas | **No hay reseñas reales.** No inventar ni maquetar testimonios |
| Fotos | **No cambian** en esta etapa (las 15 actuales de `assets/optimizado/`) |
| Canal de venta | WhatsApp `+57 310 813 7862` (`wa.me/573108137862`) |

### 0.1 Cómo se comunica el precio

El producto es **la casa completa**, exclusiva para el grupo. La referencia publicada es
**$1.320.000 COP por noche** para las 22 plazas, que equivale a $60.000 por persona. Un
grupo más pequeño **negocia**: no hay tabla de precios ni tarifa por cabeza que prometer.

Reglas:

- La cifra protagonista es el **total de la casa**, siempre acompañada de "hasta 22 personas".
- El equivalente por persona se muestra **condicionado**: "si vienen los 22, sale a
  $60.000 por persona". Es aritmética, no una tarifa.
- **Prohibido prometer precio proporcional** ("10 personas = $600.000"), prometer
  descuentos automáticos o escribir frases como *"pagas solo por las personas que vienen"*.
  El dueño negocia caso a caso y la web no puede cerrar esa puerta.
- **Prohibida la tabla de precios por tamaño de grupo.** Fijaría un precio proporcional
  que el dueño no ha autorizado. Se evaluó y se descartó (ver §11).
- **Prohibido "Desde" / "From"** delante de la tarifa: la casa tiene un precio, y una
  temporada baja que se negocia no autoriza a anunciar un piso.
- La salida para grupos pequeños es el CTA: "¿Vienen menos? Escríbenos y lo ajustamos".
  Es la consulta que interesa, no un número inventado.
- La villa **nunca se comparte** con otros huéspedes: la exclusividad es un argumento de
  venta y es cierta.
- "Sin mínimo de personas ni de noches" es cierto, es diferencial y **debe aparecer**
  (hero y bloque de tarifas): es la objeción más frecuente en alquiler de casa completa.
- Temporada baja: se invita a negociar, jamás se publica un número.

### 0.2 Lo que nunca se escribe

- Un precio por persona como tarifa cerrada (solo como equivalencia condicionada a 22).
- Prometer tarifa proporcional, descuento automático o "precio por cabeza".
- Una tabla "N personas → $X".
- Toallas, "menaje" o dotación no confirmada.
- Metros cuadrados, año de construcción, número de RNT ni políticas de cancelación
  mientras estén en §7.
- Reseñas, notas o testimonios inventados.
- Distancias o tiempos de viaje (Villavicencio, Bogotá, aeropuerto) mientras estén en §7.

### 0.3 Decisiones de esta revisión

Trazabilidad entre el informe de conversión y las tareas de este documento.

| Hallazgo del informe | Decisión | Tarea |
| --- | --- | --- |
| "Desde $1.320.000" es el techo, no el suelo | Eliminar "Desde" de los 4 sitios donde aparece | 1.2 |
| El precio no dice cuánto paga un grupo menor | Equivalencia condicionada + CTA de ajuste | 1.1, 1.6 |
| 13 enlaces a WhatsApp con 4 mensajes distintos | Un mensaje genérico + variantes de tarjeta controladas | 1.3 |
| El hero grita la marca (128 px) y susurra la propuesta (16 px) | Subir el *claim* y reescribirlo con datos | 1.4 |
| No hay condiciones de reserva | Bloque `#condiciones` **retirado**: solo repetía lo ya dicho y su título prometía un contrato inexistente | 1.5 (diferida a Fase 3) |
| "Nosotros" gasta una pantalla sin decir nada | Reemplazo por argumentos verificables | 1.7 |
| Sin `sitemap.xml` ni `robots.txt` | Añadirlos | 2.1, 2.2 |
| La `og-image` es una foto sin marca ni oferta | Rehacerla con claim y tarifa | 2.4 |
| La galería muestra 7 fotos sin ampliación | Orden + ampliación con `<dialog>` nativo | 2.5 |
| El aviso de cookies tapa el precio en la 1.ª visita y oculta la barra móvil | No pedir consentimiento si no hay etiqueta; si la hay, no tapar el CTA | 2.6 |
| Etiquetas de navegación inconsistentes; falta contacto directo | Unificar y añadir `tel:` | 2.7 |
| No hay prueba social posible todavía | Bloqueada, con requisitos explícitos | §5 |

**Descartado a propósito** (y por qué):

- **Tabla de precios por tamaño de grupo:** contradecía la regla del dueño. El informe la
  proponía como palanca de claridad; con el modelo validado habría fijado un precio
  proporcional no autorizado.
- **Rediseño visual:** la base tipográfica y de color funciona. El problema es contenido.
- **Motor de reservas, calendario, pagos en línea:** una sola propiedad que se vende por
  WhatsApp no los necesita.

---

## 1. Arquitectura del proyecto

Sitio estático bilingüe en GitHub Pages. **Sin build, sin frameworks, sin dependencias.**

```
index.html          → versión española  (canonical: .../villa-pecas-landing/)
en/index.html       → versión inglesa   (canonical: .../en/)
style.css           → única hoja de estilos, compartida por las dos
js/main.js          → carrusel de galería + menú + memoria de idioma
js/analytics.js     → banner de consentimiento + GA4 (sin ID todavía)
assets/optimizado/  → 15 imágenes WebP en uso
assets/og-image.jpg → 1200x630 para redes
scripts/            → utilidades de desarrollo (no se sirven)
  optimizar_imagenes.py
  verify.py         → puerta de verificación de §8
```

### Estructura obligatoria que no se toca

- `<html lang="es">` / `<html lang="en">`.
- Tres `<link rel="alternate" hreflang>` (es, en, x-default) **en las dos páginas**,
  con URLs absolutas a `https://estebanbogota338.github.io/villa-pecas-landing/…`.
- `canonical` autorreferente en cada versión.
- Dos bloques JSON-LD por página: `LodgingBusiness` y `FAQPage`.
- Los `id` de sección son los mismos en ambos idiomas
  (`#inicio`, `#precios` *(nuevo, §2.7)*, `#nosotros`, `#espacios`, `#galeria`, `#faq`,
  `#condiciones` *(§1.5)*, `#contacto`).
- Un solo `<h1>` por página.

### Bilingüe = dos archivos

**Todo cambio de contenido se aplica en `index.html` y en `en/index.html`.**
No hay generador: el HTML está duplicado a propósito para que Google indexe
cada idioma sin JavaScript. Si el agente toca uno y no el otro, es un bug.

---

## 2. Reglas de implementación

1. **Cero dependencias nuevas.** Nada de librerías, ni CDN, ni fuentes extra.
2. **Accesibilidad AA**: cualquier texto nuevo cumple contraste ≥ 4,5:1 (≥ 3:1 en
   texto ≥ 24 px). Áreas táctiles ≥ 44×44 px. Foco visible siempre.
3. **Sin JS para contenido**: si se puede con HTML/CSS nativo (`<details>`, `<a>`),
   no se usa JavaScript. La única excepción admitida es la ampliación de galería con
   `<dialog>` (§2.5).
4. **Sin CLS**: todo `<img>` nuevo lleva `width` y `height` (o contenedor con
   `aspect-ratio`). Nada nuevo por encima del hero.
5. **No romper el LCP**: el hero es `.hero-background` con `preload` en el `<head>`.
   No se añaden imágenes ni scripts antes de esa precarga.
6. **Español neutro de Colombia.** Nada de `tú`/`vos` mezclados; se usa `tú`.
7. Cada tarea = **un commit atómico** en una rama `feat/*`. `main` solo por merge.
8. **Ningún texto de precio lleva "Desde" / "From".**
9. **La cifra por persona siempre condicionada** a las 22 plazas, en la misma frase.
10. **El *claim* del hero no baja de 1,25 rem** (ver §1.4): es la línea que vende.
11. **Toda afirmación nueva debe ser verificable** con los datos de §0. Si no lo es,
    va a §7 y no se escribe.

---

## 3. FASE 1 — Conversión (prioridad ALTA) — ✅ COMPLETA Y DESPLEGADA

> Estado: **cerrada**. Publicada en `main` (`bf96572`) y verificada en el sitio en
> producción el 27/11/2026: hero, banda de tarifa, WhatsApp, FAQ, `#nosotros` y la
> retirada de `#condiciones`. Gate: 42/48, con los 6 rojos restantes todos de Fase 2.
> No reabrir estas tareas sin un motivo nuevo.

### 1.1 Bloque de tarifas definitivo

**Archivos:** `index.html`, `en/index.html`
**Estado:** ✅ **PUBLICADA** en `main` — merge `bf96572`, desplegada en GitHub Pages (`f3c3d90`).
**Objetivo:** que la tarifa se entienda en 5 segundos: **la casa completa**, hasta 22
personas, sin mínimos, con el equivalente por persona condicionado y una salida clara
para grupos pequeños.

- [x] Localizar `<section class="price-band" …>` (justo después del hero). **No cambiar
      clases ni estructura**: solo textos y **un** elemento nuevo (`-detail`, §3.1.b).
- [x] Dejar el contenido exacto:

| Elemento | Español | English |
| --- | --- | --- |
| `.price-band-eyebrow` | `TARIFA DE TEMPORADA ALTA` | `HIGH-SEASON RATE` |
| `.price-band-amount` | `$1.320.000` | `COP $1,320,000` |
| `.price-band-unit` | `COP / noche · casa completa` | `/ night · whole villa` |
| `.price-band-detail` *(nuevo)* | `Si vienen los 22, sale a $60.000 por persona. ¿Vienen menos? Escríbenos y lo ajustamos.` | `With all 22 guests it works out to COP $60,000 per person. Coming with fewer? Message us and we will adjust it.` |
| `.price-band-note` | `Piscina, turco, BBQ y 7 habitaciones con baño privado: la casa es solo para tu grupo. Sin mínimo de personas ni de noches. En temporada baja tenemos tarifas especiales: pregúntanos por WhatsApp.` | `Pool, steam room, BBQ and seven en-suite bedrooms: the villa is yours alone. No minimum guests, no minimum nights. In low season we have special rates — just ask us on WhatsApp.` |
| `.price-band-cta` | `Consultar disponibilidad →` | `Check availability →` |

> ⚠️ **Corrección respecto a la versión anterior de este documento.** La nota decía
> *"Pagas solo por las personas que vienen"*. Eso promete precio proporcional, que §0
> prohíbe y que el dueño no ha autorizado. Sustituida por la redacción de la tabla.
> El resto del bloque no cambia.

- [x] Actualizar la nota del bloque de contacto (`.contact-price-note`):

| Español | English |
| --- | --- |
| `Tarifa de temporada alta por la casa completa, hasta 22 personas: $1.320.000 por noche. Sin mínimo de personas ni de noches. En temporada baja hay tarifas especiales: escríbenos y lo ajustamos.` | `High-season rate for the whole villa, up to 22 guests: COP $1,320,000 per night (about US$330 at COP 4,000 per dollar — you are always charged in Colombian pesos). No minimum guests, no minimum nights. In low season we have special rates: message us and we will adjust it.` |

> ⚠️ **Corrección respecto a la versión anterior.** La nota inglesa empezaba con
> *"High-season rate per person"*, que contradecía el modelo de casa completa.

#### 3.1.b Elemento nuevo: equivalencia y salida para grupos pequeños

Se inserta **entre** `.price-band-unit` y `.price-band-note`, una sola vez por página:

```html
<p class="price-band-detail">
    Si vienen los 22, sale a <strong>$60.000</strong> por persona.
    ¿Vienen menos? Escríbenos y lo ajustamos.
</p>
```

```css
.price-band-detail {
    margin: 16px auto 0;
    max-width: 560px;
    color: var(--gold-light);   /* 4.55:1 sobre verde oscuro */
    font-size: 0.95rem;
    line-height: 1.6;
    letter-spacing: 0.3px;
}

.price-band-detail strong {
    font-weight: 500;
}
```

Cumple dos funciones: da el equivalente por persona (aritmética, no tarifa) y ofrece la
negociación a quien viene con menos gente. Va **debajo** del total.

#### 3.1.c Fuentes de verdad del precio

Si la tarifa cambia, se actualiza en **los seis sitios de cada idioma**:

| # | Dónde | Valor |
| --- | --- | --- |
| 1 | Banda de tarifa | `.price-band-amount` → total de la casa |
| 2 | Banda de tarifa | `.price-band-detail` → equivalente por persona con 22 |
| 3 | Ficha de contacto | `.contact-detail-value` de la ficha `CASA COMPLETA` / `WHOLE VILLA` |
| 4 | Barra móvil | `.mobile-bar-amount` + `.mobile-bar-unit` → total |
| 5 | JSON-LD | `priceRange` del bloque `LodgingBusiness` → total |
| 6 | FAQ 3 | texto visible **y** `mainEntity[2].acceptedAnswer.text` |

Formato exacto, sin mezclar:

| Concepto | Español | English |
| --- | --- | --- |
| Total 22 plazas | `$1.320.000` | `COP $1,320,000` |
| Equivalente por persona | `$60.000` | `COP $60,000` |

**Criterio de aceptación:** la cadena "sin mínimo" / "no minimum" aparece al menos una vez
por página, los seis puntos coinciden dentro de cada idioma, y la cifra por persona
aparece **solo** como equivalencia condicionada a las 22 plazas (lo comprueba
`scripts/verify.py`).

---

### 1.2 Eliminar "Desde" / "From" del precio

**Archivos:** `index.html`, `en/index.html`
**Estado:** ✅ **PUBLICADA** en `main` — merge `bf96572`, desplegada en GitHub Pages (`f3c3d90`).
**Motivo:** la casa tiene un precio fijo. "Desde" solo tiene sentido si existe una tarifa
por debajo, y la temporada baja se negocia en WhatsApp, no se publica. Escrito "Desde",
$1.320.000 se lee como suelo cuando en realidad es el techo.

Ocurrencias reales hoy (4 en total):

| Archivo | Antes | Después |
| --- | --- | --- |
| `index.html` | `<span class="mobile-bar-label">Desde</span>` | `<span class="mobile-bar-label">Tarifa</span>` |
| `en/index.html` | `<span class="mobile-bar-label">From</span>` | `<span class="mobile-bar-label">Rate</span>` |
| `index.html` | `"priceRange": "Desde $1.320.000 COP por noche (casa completa)"` | `"priceRange": "$1.320.000 COP por noche (casa completa, hasta 22 personas)"` |
| `en/index.html` | `"priceRange": "From COP 1,320,000 per night (whole villa)"` | `"priceRange": "COP 1,320,000 per night (whole villa, up to 22 guests)"` |

> ⚠️ **No tocar** las apariciones dentro de textos de `alt` o copy
> (`"…desde el turco de Villa Pecas"`, `"…from the steam room…"`). Solo el precio.

**Criterio de aceptación:**

```bash
grep -n ">Desde<\|Desde \$" index.html      # sin resultados
grep -n ">From<\|From COP" en/index.html    # sin resultados
```

---

### 1.3 Unificar los CTA de WhatsApp

**Archivos:** `index.html`, `en/index.html`
**Estado:** ✅ **PUBLICADA** en `main` — merge `bf96572`, desplegada en GitHub Pages (`f3c3d90`).
**Situación:** hay **13 enlaces `wa.me` por página** con **4 mensajes distintos**. Tres de
ellos son casi idénticos, pero el de las tarjetas dice *"me interesa la Piscina"*, que en
un modelo de casa completa suena a que se alquila la piscina por separado.

**Plantilla única** (dos variantes, sin excepciones):

```python
# Generador de URLs. Usar la salida VERBATIM, sin re-codificar a mano.
from urllib.parse import quote
TEL = "573108137862"
def wa(msg):
    return "https://wa.me/%s?text=%s" % (TEL, quote(msg, safe=""))

GEN_ES = "Hola, vengo de la web de Villa Pecas. Somos ___ personas y queremos venir del ___ al ___. ¿Está disponible y cuánto sería en total?"
GEN_EN = "Hi, I'm coming from the Villa Pecas website. We are ___ guests and we'd like to come from ___ to ___. Is it available, and what would the total be?"

CARD_ES = "Hola, vengo de la web de Villa Pecas. Me interesó {espacio} y quiero consultar disponibilidad para mi grupo."
CARD_EN = "Hi, I'm coming from the Villa Pecas website. I liked {espacio} and I'd like to check availability for my group."
```

> **Por qué los huecos `___` en `GEN`:** el mensaje genérico es el de mayor intención
> (hero, navbar, banda de precio, contacto, footer, barra móvil). Con la estructura
> "somos \_\_\_ personas / del \_\_\_ al \_\_\_" el dueño recibe fecha y tamaño de grupo en
> el **primer** mensaje, así su primera respuesta ya es una cotización. Si el dueño prefiere
> no recibir mensajes a medio llenar, la alternativa aprobada es:
> `Hola, vengo de la web de Villa Pecas y quiero consultar disponibilidad para mi grupo.`

**Reparto de mensajes (13 enlaces):**

| `data-cta` | Mensaje | Nota |
| --- | --- | --- |
| `navbar` | GEN | |
| `hero` | GEN | |
| `banda-precio` | GEN | |
| `contacto-numero` | GEN | |
| `contacto-boton` | GEN | |
| `footer` | GEN | |
| `barra-movil` | GEN | |
| `card-piscina` | CARD `la Piscina` | |
| `card-bbq` | CARD `la Zona BBQ` | |
| `card-turco` | CARD `el Turco` | |
| `card-habitaciones` | CARD `las Habitaciones` | |
| `card-cocina` | CARD `la Cocina equipada` | |
| `card-cafe` | CARD `la Estación de café` | |

En inglés, `espacio` es `the Pool`, `the BBQ Area`, `the Steam Room`, `the Bedrooms`,
`the Full Kitchen`, `the Coffee Station`.

**Reglas de los enlaces (todas obligatorias):**

- `href` exacto, generado con `wa()`.
- `target="_blank"` y `rel="noopener"`.
- `data-cta` **único y estable** (no cambiarlo: hay un evento de GA4 que depende de él).
- Todos los enlaces de una página apuntan al mismo número `573108137862`.

#### 1.3.b Etiqueta de las tarjetas de espacio

**Motivo:** "Cotizar este espacio" bajo una foto de la piscina sugiere que la piscina se
alquila aparte. En el modelo de casa completa, el CTA correcto es de disponibilidad.

- [x] En las 6 tarjetas de `.room-card`, cambiar el texto visible
      `Cotizar este espacio` → `Consultar disponibilidad`.
- [x] Conservar el `<span class="sr-only">: <Nombre del espacio></span>` tal como está
      (accesibilidad) y **no** tocar `data-cta`.

**Criterio de aceptación:** 13 enlaces por página, todos con `text=` y solo dos
mensajes base (GEN y CARD); ninguna variante huérfana; ninguna tarjeta dice "Cotizar".

---

### 1.4 Reescritura del Hero (contenido **y** jerarquía)

**Archivos:** `index.html`, `en/index.html`, `style.css`
**Estado:** ✅ **PUBLICADA** en `main` — merge `bf96572`, desplegada en GitHub Pages (`f3c3d90`).
**Objetivo:** que el hero responda *qué es*, *para cuántos*, *dónde* y *qué hago ahora*.
Hoy vende "experiencia", no menciona que se alquila la casa entera ni que no hay mínimos,
y la línea que sí vende se renderiza a 16 px (0,95 rem móvil) bajo un logotipo de 128 px.

**Estructura que NO se toca:**

```html
<h1 class="hero-title">
    <span class="hero-title-brand">VILLA PECAS</span>
    <span class="hero-title-claim">…</span>
</h1>
```

**Contenido nuevo:**

| Elemento | Español | English |
| --- | --- | --- |
| `.hero-eyebrow` | `PARA GRUPOS DE HASTA 22 · SIN MÍNIMO DE NOCHES` | `FOR GROUPS OF UP TO 22 · NO MINIMUM STAY` |
| `.hero-title-brand` | `VILLA PECAS` | `VILLA PECAS` |
| `.hero-title-claim` | `Casa entera con piscina en Restrepo, Meta` | `A whole villa with pool in Restrepo, Meta` |
| `.hero-description` | `Piscina con vista al valle, turco, BBQ y siete habitaciones con baño privado. La casa es toda tuya, sin mínimo de noches, y ajustamos la tarifa si vienen menos de 22.` | `Pool with valley views, steam room, BBQ and seven en-suite bedrooms. The house is all yours, no minimum stay, and we adjust the rate if you come with fewer than 22.` |
| `.hero-button` | `Consultar disponibilidad` | `Check availability` |

> El `.hero-button` mantiene su `<span>→</span>` interno y su `data-cta="hero"`.

#### 1.4.b Jerarquía tipográfica (obligatorio)

Editar los valores existentes en `style.css`; **no duplicar reglas**.

| Regla | Breakpoint | Antes | Después |
| --- | --- | --- | --- |
| `.hero-title-claim` | base (línea ~297) | `font-size: clamp(1rem, 1.6vw, 1.25rem)` | `font-size: clamp(1.25rem, 2.2vw, 1.7rem)` + `line-height: 1.35` |
| `.hero-title-claim` | `max-width: 850px` (~1211) | `font-size: 0.95rem` | `font-size: 1.15rem` |
| `.hero-title-claim` | `max-width: 500px` (~1334) | `font-size: 0.9rem` | `font-size: 1.05rem` |
| `.hero-eyebrow` | `max-width: 500px` (~1325) | `letter-spacing: 2px` | `letter-spacing: 1.5px` |

El `line-height: 1.35` es imprescindible: `.hero-title` hereda `line-height: 0.9`, que con
un *claim* más grande solaparía las líneas. El *eyebrow* nuevo es más largo; si a 360 px
parte en tres líneas, reducirlo a `PARA GRUPOS DE HASTA 22` en `.hero-eyebrow`.

**Criterio de aceptación:**

- El `<h1>` conserva las palabras `villa`, `piscina` y `Restrepo` (SEO local).
- El texto del hero no supera 3 líneas a 1440 px ni 4 a 360 px.
- `.hero-title-claim` mide **≥ 20 px** a 1440 px y **≥ 16 px** a 390 px.
- `.hero-eyebrow` y `.hero-description` siguen cumpliendo contraste sobre la foto
  (el overlay ya está calibrado; no cambiarlo).

---

### 1.5 Bloque "Condiciones de Reserva"

**Archivos:** `index.html`, `en/index.html`, `style.css`
**Estado:** 🔒 **DIFERIDA a Fase 3** — la sección llegó a publicarse en la rama y se retiró.
**Ubicación prevista:** sección nueva entre `#faq` y `#contacto`.
**Id:** `condiciones` (el mismo en ambos idiomas).

> **Por qué se difiere.** La primera versión del bloque se construyó solo con lo que no
> estaba bloqueado en §7, y el resultado fue siete filas que repetían el precio, la
> exclusividad y los mínimos que ya están en la banda de tarifa y en `#nosotros`, con dos
> filas cuyo contenido era la palabra "Ninguno". Un bloque titulado "Lo que debes saber
> antes de reservar" que no dice nada de cancelación, abono, check-in ni pagos anuncia un
> hueco: mete dudas que el comprador no tenía. **No se reintroduce hasta que existan, como
> mínimo, check-in/check-out, abono, política de cancelación y métodos de pago.**

**Estructura:**

```html
<section class="conditions" id="condiciones" aria-labelledby="conditions-title">
    <div class="conditions-header">
        <p class="conditions-eyebrow">CONDICIONES</p>
        <h2 id="conditions-title">LO QUE DEBES SABER ANTES DE RESERVAR.</h2>
    </div>
    <dl class="conditions-list">
        <div class="condition">
            <dt>Precio</dt>
            <dd>$1.320.000 COP por noche por la casa completa, hasta 22 personas.</dd>
        </div>
        <!-- … -->
    </dl>
</section>
```

**Contenido confirmado (publicar solo esto):**

| Término ES / EN | Definición ES | Definición EN |
| --- | --- | --- |
| `Precio` / `Price` | `$1.320.000 COP por noche por la casa completa, hasta 22 personas. Si vienen los 22, equivale a $60.000 por persona.` | `COP $1,320,000 per night for the whole villa, up to 22 guests. With all 22 it works out to about COP $60,000 per person.` |
| `Grupos más pequeños` / `Smaller groups` | `Si vienen menos de 22, la tarifa se ajusta. Escríbenos y lo hablamos.` | `Coming with fewer than 22? The rate adjusts. Message us and we will work it out.` |
| `Exclusividad` / `Exclusivity` | `La villa es solo para tu grupo: no se comparte con otros huéspedes.` | `The villa is yours alone: no other guests.` |
| `Mínimo de personas` / `Minimum guests` | `Ninguno.` | `None.` |
| `Mínimo de noches` / `Minimum stay` | `Ninguno.` | `None.` |
| `Temporada baja` / `Low season` | `Tenemos tarifas especiales. Consúltanos por WhatsApp.` | `We have special rates. Ask us on WhatsApp.` |
| `Reserva` / `Booking` | `Todo se confirma y se acuerda por WhatsApp directamente con el dueño.` | `Everything is confirmed and agreed on WhatsApp, directly with the owner.` |

> La definición de `Precio` decía solo "(equivale a $60.000 por persona)". Se condiciona
> a "si vienen los 22" para no prometer proporcionalidad (§0.1).

**Prohibido escribir** hasta que exista el dato en §7: horarios de check-in/check-out,
abono o anticipo, política de cancelación, métodos de pago, mascotas, normas de ruido.

**Estilos:** reutilizar el patrón visual del FAQ (fondo `--cream`, tipografía de display
para `dt`, `--text` para `dd`). Sin JS. `dl`/`dt`/`dd` accesibles.

- Al reintroducir el bloque en Fase 3, añadir también su enlace en la navegación del
  footer (`.footer-navigation`), entre FAQ y Contacto, en los dos idiomas.
  *(La primera versión se publicó con ese enlace y se retiró junto con la sección.)*

**Criterio de aceptación:** bloque sin datos "pendientes" visibles, contraste AA,
sin saltos en la jerarquía de encabezados (h2 dentro de la sección), y el enlace del
footer resuelve.

---

### 1.6 Alinear el FAQ con el modelo de casa completa

**Archivos:** `index.html`, `en/index.html` (HTML **y** JSON-LD)
**Estado:** ✅ **PUBLICADA** en `main` — merge `bf96572`, desplegada en GitHub Pages (`f3c3d90`).
**Motivo:** la respuesta 3 del FAQ es **correcta** pero **incompleta**: confirma que el
precio es por la casa completa y no dice el equivalente por persona, el "sin mínimo" ni
la salida para grupos pequeños. Es la respuesta más leída de la página.

> ⚠️ **Corrección respecto a la versión anterior de este documento**, que afirmaba que
> esa respuesta era "incorrecta con el modelo real (por persona)". El modelo validado es
> casa completa: la respuesta no está mal, está incompleta. Eso cambia también el orden
> de ejecución (§10).

| Español | English |
| --- | --- |
| `El precio de $1.320.000 COP por noche es por la casa completa, hasta 22 personas: si vienen los 22, sale a $60.000 por persona. No hay mínimo de personas ni de noches. Si vienen menos de 22, la tarifa se ajusta: escríbenos por WhatsApp con tus fechas y la calculamos. En temporada baja también tenemos tarifas especiales.` | `COP $1,320,000 per night is for the whole villa, up to 22 guests: with all 22 it works out to COP $60,000 per person. There is no minimum number of guests and no minimum stay. Coming with fewer than 22? The rate adjusts — message us with your dates and we will work it out. We also have special rates in low season.` |

- [x] Actualizar el `<p>` de la respuesta 3 en las dos páginas.
- [x] Actualizar el **mismo texto** en `mainEntity[2].acceptedAnswer.text` del `FAQPage`.
- [x] Comprobar que el texto visible y el del schema son idénticos carácter por carácter
      (lo comprueba `scripts/verify.py`).

#### 1.6.b Respuestas 5 y 6: honestidad sin autogol

Las respuestas actuales son honestas pero se sabotean solas.

**FAQ 5 — agua caliente.** Hoy: *"…no contamos con agua caliente, pero te aseguramos que
el clima del Meta te hará olvidarlo."* La broma resta credibilidad a un dato serio.

| Español | English |
| --- | --- |
| `No tenemos agua caliente: en el Meta hace calor todo el año y las duchas son frías. Si vienes con alguien que la necesite, escríbenos antes y lo hablamos.` | `We don't have hot water: it is warm all year round in Meta and the showers are cold. If you are coming with someone who needs it, message us beforehand and we will talk it through.` |

**FAQ 6 — fiestas.** Hoy: *"¡Sí! De hecho, hemos sido el escenario de celebraciones
inolvidables como fiestas de 15 años."* Un "sí" sin condiciones atrae al peor huésped y
deja al dueño sin argumento cuando hay que poner límites.

| Español | English |
| --- | --- |
| `Sí: hemos celebrado cumpleaños y fiestas de 15 años. Cuéntanos qué tienes en mente y te decimos qué es posible y con qué condiciones.` | `Yes: we have hosted birthdays and quinceañera parties. Tell us what you have in mind and we will tell you what is possible and under what conditions.` |

> No se publican aforo, hora de silencio ni cargos por evento: están en §7.

**Criterio:** el FAQ visible y el JSON-LD coinciden en las 7 respuestas; la respuesta 3
da la casa completa, el equivalente condicionado, el "sin mínimo" y la salida para grupos
pequeños.

---

### 1.7 "La casa es toda tuya" — sustituir el copy genérico de Nosotros

**Archivos:** `index.html`, `en/index.html` (solo contenido dentro de `.about`)
**Estado:** ✅ **PUBLICADA** en `main` — merge `bf96572`, desplegada en GitHub Pages (`f3c3d90`).
**Motivo:** `#nosotros` ocupa una pantalla completa en móvil para decir *"desconectarse
del ritmo cotidiano"* y *"conectar con lo esencial"*, que podría estar en cualquier
villa del mundo. Es el hueco natural de la diferenciación y hoy está desperdiciado.

**Estructura que NO se toca:** `.about-image`, `.about-eyebrow`, `h2`, `.about-divider`,
los dos `.about-text` y `.about-button`.

| Elemento | Español | English |
| --- | --- | --- |
| `.about-eyebrow` | `POR QUÉ VILLA PECAS` | `WHY VILLA PECAS` |
| `h2` | `LA CASA ES<br>TODA TUYA.` | `THE WHOLE VILLA<br>IS YOURS.` |
| `.about-text` (1) | `No compartes la villa con nadie: las 22 plazas son para tu grupo. Nada de recepciones, horarios ni vecinos de pasillo.` | `You don't share the villa with anyone: all 22 places are for your group. No reception desk, no schedules, no strangers in the hallway.` |
| `.about-text` (2) | `Siete habitaciones, todas con baño privado, cocina equipada, zona BBQ y parqueadero privado, con la piscina y el turco a pocos pasos.` | `Seven bedrooms, all en-suite, a full kitchen, BBQ area and private parking, with the pool and steam room a few steps away.` |
| `.about-button` | `VER LOS ESPACIOS` | `SEE THE SPACES` |

**Criterio:** ningún párrafo del bloque es intercambiable con el de otra villa; todas las
afirmaciones se sostienen con §0; el botón sigue apuntando a `#espacios`.

---

## 4. FASE 2 — SEO y estructura (prioridad MEDIA) — ✅ COMPLETA Y DESPLEGADA, SALVO 2.3

> Estado: **cerrada** el 29/11/2026. Publicada en `main` (`d377f2d`) y verificada:
> gate 48/48, sin desbordamiento horizontal a 360, 390, 768 y 1440 px, `sitemap.xml` y
> `robots.txt` publicados, aviso de cookies inactivo mientras no haya ID de GA, galería
> con ampliación nativa. **Solo queda la 2.3**, que no se puede hacer sin los assets.
> No reabrir estas tareas sin un motivo nuevo.

### 2.1 `sitemap.xml`

**Archivo nuevo:** `sitemap.xml` en la raíz.
**Estado:** ✅ **PUBLICADA** en `main` — merge `d377f2d` (commit `ebd6108`).

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:xhtml="http://www.w3.org/1999/xhtml">
  <url>
    <loc>https://estebanbogota338.github.io/villa-pecas-landing/</loc>
    <xhtml:link rel="alternate" hreflang="es" href="https://estebanbogota338.github.io/villa-pecas-landing/"/>
    <xhtml:link rel="alternate" hreflang="en" href="https://estebanbogota338.github.io/villa-pecas-landing/en/"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="https://estebanbogota338.github.io/villa-pecas-landing/"/>
    <changefreq>monthly</changefreq>
    <priority>1.0</priority>
  </url>
  <url>
    <loc>https://estebanbogota338.github.io/villa-pecas-landing/en/</loc>
    <xhtml:link rel="alternate" hreflang="es" href="https://estebanbogota338.github.io/villa-pecas-landing/"/>
    <xhtml:link rel="alternate" hreflang="en" href="https://estebanbogota338.github.io/villa-pecas-landing/en/"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="https://estebanbogota338.github.io/villa-pecas-landing/"/>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
  </url>
</urlset>
```

> **No incluir `<lastmod>`** salvo que se genere automáticamente. Una fecha falsa o
> desactualizada es peor que no ponerla.

- [x] Añadir `<link rel="sitemap" type="application/xml" href="/sitemap.xml">` en el
      `<head>` de las dos páginas.

**Criterio:** el XML parsea, las 3 hreflang coinciden carácter por carácter con las del
`<head>`, y `https://…/sitemap.xml` responde 200 tras el deploy.

---

### 2.2 `robots.txt`

**Archivo nuevo:** `robots.txt` en la raíz.
**Estado:** ✅ **PUBLICADA** en `main` — merge `d377f2d` (commit `4f87cc0`).

```
User-agent: *
Allow: /

Sitemap: https://estebanbogota338.github.io/villa-pecas-landing/sitemap.xml
```

**Criterio:** responde 200 y el `Sitemap:` apunta a una URL que existe.

---

### 2.3 Bloque "Cómo llegar" con Waze (sustituye la foto repetida de contacto)

**Archivos:** `index.html`, `en/index.html`, `style.css` (+ `assets/mapa.webp` si se elige
imagen estática)
**Estado:** ⚠️ **ABIERTA — es la única tarea viva de la Fase 2.** Los datos ya están; falta
elegir el mecanismo del mapa (§2.3.c) e implementar.
**Origen:** el `.contact-image` de la sección de contacto usa `TurcoGrid.webp`, el **mismo
archivo** que la tarjeta "Turco" de `#espacios` (líneas ~784 y ~1089 de `index.html`). Es
una columna entera de pantalla repitiendo una foto de dos centímetros más arriba. Se
sustituye por información útil.

#### 2.3.a Decisión tomada: se publica el pin exacto

**El dueño autorizó explícitamente el 29/11/2026 invertir la regla de §0.** Antes la
dirección exacta se enviaba por WhatsApp al confirmar; ahora se publica el punto, porque
el problema real —gente que acaba al otro lado del río siguiendo Google Maps— cuesta más
que la privacidad que protegía. La opción A queda aprobada; B y C se descartan.

Datos confirmados por el dueño:

| Dato | Valor |
| --- | --- |
| Coordenadas | `4.294732, -73.55911` — ⚠️ el pin de la ficha de Google está 30 m al sur (`4.294469, -73.559167`); ver §5.1 |
| Plus Code | `67P87CVR+V9` |
| Enlace de Waze | `https://waze.com/ul?ll=4.294732%2C-73.55911&navigate=yes` |
| Nombre del destino | `Villa Pecas – vía Restrepo/Cumaral` (nunca solo "Restrepo") |
| Referencia del acceso | carteles que dicen **"VILLA PECAS"** con flechas |
| Desde Bogotá | **≈4 h** saliendo por Usme, entre semana. Referencia del dueño: 4 h exactas saliendo un día de semana a las 3:33 p. m. |
| Desde Villavicencio | ⏳ pendiente (§2.3.e) |
| Municipio | límite exacto entre Restrepo y Cumaral. **Se conserva "Restrepo, Meta"** en el texto por reconocimiento, no por exactitud catastral |

> **Municipio: cerrado.** OpenStreetMap sitúa el punto en Cumaral
> (`display_name: "Cumaral, Piedemonte, Meta, 501031"`), a unos 3,7 km del casco urbano de
> Restrepo. El dueño confirma que **está justo en el límite** y decide conservar
> "Restrepo, Meta" en el texto porque es el municipio conocido. No se cambia el copy ni el
> `address` del JSON-LD. La mitigación del riesgo de quedarse corto es el **nombre del
> destino en Waze**, que sí lleva los dos municipios.
>
> Nota para Fase 3: al crear la ficha de Google, la dirección tendrá que declarar un
> municipio. Ahí conviene confirmar el dato catastral, porque Google no acepta "límite
> entre dos".

#### 2.3.b Contenido del panel

Sustituye `.contact-image` por `.contact-location`, misma columna, sin tocar el resto de
la sección:

```html
<div class="contact-location">
    <p class="contact-location-eyebrow">CÓMO LLEGAR</p>

    <a class="contact-map"
       href="https://waze.com/ul?ll=4.294732%2C-73.55911&navigate=yes"
       target="_blank" rel="noopener"
       aria-label="Abrir la ubicación de Villa Pecas en Waze">
        <img src="assets/optimizado/mapa.webp" width="1130" height="1040"
             loading="lazy" decoding="async"
             alt="Mapa del acceso a Villa Pecas desde la vía entre Restrepo y Cumaral">
    </a>

    <ul class="contact-route">
        <li>Desde Bogotá: <strong>≈4 h</strong> saliendo por Usme, entre semana.</li>
        <li>Desde Villavicencio: <strong>[X] min</strong>.</li>
        <li>Acceso: carteles que dicen <strong>"VILLA PECAS"</strong> con flechas.</li>
    </ul>

    <a class="contact-waze"
       href="https://waze.com/ul?ll=4.294732%2C-73.55911&navigate=yes"
       target="_blank" rel="noopener" data-cta="contacto-waze">
        Abrir en Waze <span aria-hidden="true">→</span>
    </a>

    <p class="contact-route-note">
        Usa Waze, no Google Maps: el mapa de Google cruza el río por un paso que no
        existe y te deja en la otra orilla.
    </p>

    <p class="contact-route-pluscode">
        Plus Code: <code>67P87CVR+V9</code>
        <span class="contact-attribution">© OpenStreetMap</span>
    </p>
</div>
```

Reglas técnicas:

- **Nada de `<iframe>`.** El dueño eligió imagen estática enlazada (§2.3.c). Un enlace no
  carga cookies ni peticiones de terceros; un `iframe` sí.
- **Un solo enlace de Waze, sin JavaScript.** `https://waze.com/ul?ll=…&navigate=yes` es el
  universal link oficial: en móvil con Waze instalado abre la app, y en escritorio abre el
  mapa web de Waze. **No hace falta detectar el dispositivo** ni usar el esquema
  `waze://`, que rompería el escritorio.
- **Dos enlaces a Waze, no uno:** la imagen y el botón. La imagen es un extra táctil, el
  botón es el CTA medible. La imagen lleva `aria-label` propio para que no se anuncie como
  "imagen" dos veces.
- El enlace se abre en pestaña nueva con `rel="noopener"`; el botón lleva `data-cta`.
- El **Plus Code** va en texto seleccionable: funciona en Google Maps y en Waze, se puede
  copiar, dictar por teléfono y va en un folleto o en un QR.
- **Las coordenadas en crudo no se muestran**: solo viven en el `href`. En pantalla van el
  Plus Code y el botón.
- En móvil el panel ocupa menos que la foto (320 px), así que la sección se acorta: es
  ganancia, no pérdida.
- Contraste AA sobre `--green-dark`; botón y enlace de imagen con área táctil ≥ 44 px.


#### 2.3.c El mapa: imagen estática enlazada (decisión cerrada)

**Decisión del dueño (29/11/2026): imagen estática que enlaza a Waze.** Se descarta el
`iframe` de Waze: costaría cientos de KB de JS y teselas, cargaría cookies de waze.com
—justo lo que la 2.6 acaba de dejar en cero— y para un lector de pantalla sería una caja
opaca. El objetivo del bloque no es explorar el mapa, es llegar.

**Especificación del asset** — `assets/optimizado/mapa.webp`:

> ✅ **Ya generado** (`cab032a`): `assets/optimizado/mapa.webp`, 1130×1040, WebP, 42 KB,
> compuesto desde teselas de OpenStreetMap sobre el punto exacto, con marcador, etiqueta
> "VILLA PECAS / vía Restrepo / Cumaral" y crédito `© OpenStreetMap` incrustado. El script
> reproducible está en `scripts/generar_mapa.py` (`--zoom`, `--provider`). El
> implementador **no tiene que generarlo**, solo integrarlo.

| Requisito | Valor |
| --- | --- |
| Tamaño | 1130×1040 px (2× del hueco de escritorio, 565×520) |
| Formato y peso | WebP, ≤ 80 KB |
| Encuadre | el **punto exacto y el acceso**, no una vista de ciudad ni del departamento. El huésped tiene que reconocer el cruce |
| Marcador | punto o chincheta sobre `4.294732, -73.55911` |
| Leyenda | la palabra **"VILLA PECAS"** junto al marcador (es lo que dicen los carteles) |
| Atribución | **`© OpenStreetMap`** visible en el panel o incrustada en la imagen |

> ⚠️ **No usar capturas de Google Maps ni de Waze.** Su licencia no permite publicar el
> mapa en un sitio propio. La imagen se genera de teselas de OpenStreetMap (o se dibuja
> como esquema), y la atribución es obligatoria.

Si el implementador no puede obtener teselas, **no inventa un mapa**: avisa y se resuelve
con un esquema de líneas (vía principal → cruce → acceso) dibujado como SVG y exportado a
WebP. Un esquema honesto es mejor que un mapa falso.

#### 2.3.d FAQ 2: el aviso de Google Maps

Hoy dice que la ubicación exacta se envía por WhatsApp. Debe pasar a:

> Estamos en el límite entre Restrepo y Cumaral, sobre la vía que une los dos municipios.
> En la sección de contacto tienes el mapa, el botón de Waze y el Plus Code. **No uses
> Google Maps para el tramo final**: te manda al otro lado del río. Si te pierdes,
> escríbenos y te guiamos.

Ese aviso, además de útil, es una señal de que quien gestiona la casa conoce el terreno.

#### 2.3.e Lo que falta

**Ya entregado:** coordenadas, Plus Code, nombre del destino, texto de los carteles,
tiempo desde Bogotá, decisión del municipio y mecanismo del mapa.

**Pendiente (no bloquea la implementación):**

1. **Minutos desde Villavicencio.** Si no llega, se omite esa línea y el panel queda con
   Bogotá y el acceso. No se inventa.

**Criterio de aceptación:** la foto repetida desaparece; el panel se lee a 360 px sin
desbordar; el enlace de Waze abre la app en móvil; el Plus Code se puede seleccionar; los
diez dígitos de las coordenadas no aparecen en pantalla (solo en el `href` y en el Plus
Code); el FAQ 2 es coherente con la decisión A; gate en 48/48.


---

### 2.4 `og-image` con marca y oferta

**Archivos:** `assets/og-image.jpg`, `index.html`, `en/index.html`
**Estado:** ✅ **PUBLICADA** en `main` — merge `d377f2d`. La primera versión no se leía en la miniatura de 300 px y se corrigió en `1ab2432`: tres líneas grandes, tarifa en blanco y degradado más profundo, con contraste medido de 5,96:1 / 7,54:1 / 7,21:1.

**Motivo:** hoy `assets/og-image.jpg` es la foto de la piscina sin logo, sin claim y sin
tarifa. Es exactamente lo que ve el comprador cuando alguien le comparte el enlace por
WhatsApp o Instagram — el canal principal del negocio. Un enlace compartido hoy no dice
`villa`, no dice `22 personas` y no dice precio.

**Especificación:**

- 1200×630 px, JPG, ≤ 150 KB.
- Base: `assets/optimizado/TurcGal.webp` recortada a 1200×630 (la toma con la piscina y
  el valle a través del cristal es la más vendedora del set). **No se usan fotos nuevas.**
- Velo verde `#315A46` al 55 % para garantizar contraste del texto.
- Tres líneas de texto, alineadas a la izquierda, márgenes de 64 px:
  1. `VILLA PECAS` — Cormorant Garamond 700, ~76 px, `#FEFDF8`.
  2. `Casa entera con piscina · Restrepo, Meta` — Montserrat 500, ~34 px, `#F3EFE1`.
  3. `$1.320.000 / noche · hasta 22 personas` — Montserrat 500, ~30 px, `#D8C48C`.
- Sin "Desde" (regla §2.8).

- [x] Sustituir `assets/og-image.jpg`.
- [x] Verificar que `og:image`, `og:image:width`, `og:image:height`, `og:image:alt` y
      `twitter:image` siguen apuntando a la ruta absoluta correcta.
- [x] Actualizar `og:image:alt`: `Villa Pecas: casa entera con piscina en Restrepo, Meta,
      hasta 22 personas`.

**Criterio:** al pegar la URL en WhatsApp se ve el logo, el claim y la tarifa, legibles en
la miniatura de 300 px de ancho.

---

### 2.5 Galería: orden y ampliación

**Archivos:** `index.html`, `en/index.html`, `js/main.js`, `style.css`
**Estado:** ✅ **PUBLICADA** en `main` — merge `d377f2d` (commit `92e2e09`).

**Motivo:** la galería muestra 7 fotos en un carrusel sin ampliación, sin leyenda y con
una foto (parqueadero) que resta más de lo que suma. Es el único sitio donde el comprador
puede "entrar" a la casa antes de reservar.

- [x] **Ordenar** los slides por capacidad de venta:
      `TurcGal` → `PiscGal` → `SHumedGal` → `BBQGal` → `CocGal` → `SSecaGal` → `ParqGal`.
      (Hoy `BBQGal` va tercero y `SHumedGal` cuarto: intercambiarlos.)
- [x] Actualizar los `aria-label` de "n de 7" si cambia el orden.
- [x] **Ampliación con `<dialog>` nativo** — única excepción a la regla de "sin JS":

```html
<div class="gallery-slide" role="group" aria-roledescription="diapositiva" aria-label="1 de 7">
    <button type="button" class="gallery-zoom" data-full="assets/optimizado/TurcGal.webp"
            aria-label="Ampliar foto: vista al valle desde el turco">
        <img src="assets/optimizado/TurcGal.webp" decoding="async"
             alt="Vista panorámica al valle y a la piscina desde el turco de Villa Pecas">
    </button>
</div>

<dialog class="lightbox" id="lightbox" aria-label="Foto ampliada">
    <img id="lightbox-img" src="" alt="">
    <button type="button" class="lightbox-close" aria-label="Cerrar">×</button>
</dialog>
```

```js
/* Un solo listener delegado basta para las 7 fotos. */
document.addEventListener('click', (event) => {
    const zoom = event.target.closest('.gallery-zoom');
    if (!zoom) return;
    const dialog = document.getElementById('lightbox');
    const img = document.getElementById('lightbox-img');
    img.src = zoom.dataset.full;
    img.alt = zoom.querySelector('img').alt;
    dialog.showModal();
});
```

> Solo si el detalle anterior se considera demasiado: **dejar la galería como está** y
> no implementar esta tarea a medias. Un lightbox mal hecho es peor que ninguno.

**Criterio:** el orden nuevo se ve en ambos idiomas; el lightbox abre y cierra con
teclado (`Esc`) y clic fuera; no se añade ninguna dependencia; el contador "n / 7" sigue
correcto; `scrollWidth == clientWidth` a 360 px.

---

### 2.6 El aviso de cookies no puede tapar el precio

**Archivos:** `js/analytics.js`, `style.css`
**Estado:** ✅ **PUBLICADA** en `main` — merge `d377f2d` (commit `dc0f136`). Verificado en navegador: en carga limpia no aparece el aviso y la barra móvil queda visible.

**Motivo (verificado en navegador):** en la primera visita el aviso es un panel fijo
centrado abajo que **cubre la banda de tarifa** y, en móvil, además **oculta la barra
fija de reserva** (`html.has-banner .mobile-bar`). Es decir: en la única visita que
muchos usuarios hacen, el aviso tapa el precio y desactiva el CTA principal. Y como
`GA_MEASUREMENT_ID` sigue siendo el placeholder, hoy ese peaje no compra ni un dato.

- [x] **Mientras no haya ID de GA4**, no mostrar el aviso: en `loadAnalytics()`/arranque,
      si `GA_MEASUREMENT_ID` contiene `XXXX`, salir sin `banner.hidden = false`.
      No se pide consentimiento para una etiqueta que no se carga.
- [x] **Cuando exista el ID**, el aviso pasa a barra compacta (`max-width: 420px`,
      alineada abajo a la izquierda) y **la barra móvil no se oculta**: se desplaza
      (`bottom: 96px`) mientras el aviso esté abierto.
- [x] No se modifica la lógica de consentimiento ni las claves de `localStorage`.

**Criterio:** en una carga limpia a 390×844 y a 1440×900, el precio de la banda de tarifa
y el CTA de la barra móvil son visibles y clicables sin cerrar nada.

---

### 2.7 Navegación coherente y contacto directo

**Archivos:** `index.html`, `en/index.html`, `style.css`
**Estado:** ✅ **PUBLICADA** en `main` — merge `d377f2d` (commit `bdb747f`). El nombre accesible del enlace de llamada se corrigió después (`5c736d2`): `aria-label="Llamar al +57 310 813 7862"`.

- [x] Añadir `id="precios"` a `<section class="price-band" aria-labelledby="price-band-name">`
      (permite enlazar "ver precios" desde el hero y el menú sin cambiar la estructura).
      No tocar `aria-labelledby`.
- [x] Unificar la etiqueta del menú: hoy el navbar dice `COMODIDADES` y el footer
      `ESPACIOS` para el mismo ancla `#espacios`. Usar **`ESPACIOS`** en los dos.
      En inglés: `AMENITIES` → `SPACES` en el navbar (el footer ya dice `SPACES`).
- [x] Añadir una vía telefónica en el bloque `RESERVAS` del footer. **Ojo: el número del
      footer no es texto plano**, es un enlace a `wa.me`; no se sustituye, se le añade
      debajo un segundo enlace con el mismo número y `href="tel:+573108137862"`:

```html
<a href="tel:+573108137862" class="footer-tel-link">Llamar</a>
<!-- en/index.html: "Call" -->
```

```css
.footer-tel-link {
    display: inline-flex;
    align-items: center;
    min-height: 44px;           /* área táctil mínima */
    color: rgba(255, 255, 255, 0.75);
    font-size: 0.78rem;
    letter-spacing: 0.5px;
    text-decoration: underline;
    text-underline-offset: 3px;
}

.footer-tel-link:hover {
    color: var(--gold);
}
```

  El número no se duplica: ya está arriba como enlace de WhatsApp.

**Criterio:** las dos páginas usan la misma etiqueta en navbar y footer; `#precios`
resuelve y no rompe `aria-labelledby`; el `tel:` marca correctamente en móvil y tiene
área táctil ≥ 44 px; el gate de §2.7 pasa en verde en ambos idiomas.

---

## 5. FASE 3 — Confianza y prueba social — 🔓 PARCIALMENTE DESBLOQUEADA

**La ficha de Google ya existe**: el dueño la entregó el 29/11/2026. Sigue faltando
material que solo puede producir él (reseñas, fotos nuevas, RNT) y la cuenta de Instagram.

### 5.1 Google Business Profile — ✅ existe, hay que arreglarla

Datos reales de la ficha (captura del dueño, 30/11/2026):

| Dato | Valor |
| --- | --- |
| Nombre | `Villa Pecas Casa campestre` |
| Categoría | `Farmstay` |
| Ficha | `https://maps.app.goo.gl/ofQUxy6DdyAtssn78` |
| Enlace para pedir reseña | `https://g.page/r/Ce7ktzIIsV-dECE/review` |
| Sitio web en la ficha | `estebanbogota338.github.io` ✅ |
| Teléfono | `310 8137862` |
| Pin (coordenadas del panel) | `4.294469, -73.559167` |
| Plus Code del panel | `7CVR+Q8P, Cumaral, Meta` |

El enlace de reseña es el que hay que enviar por WhatsApp al terminar cada estadía: es la
vía más corta entre "huésped contento" y "reseña pública".

> ⚠️ **Discrepancia de coordenadas: 30 metros.** El pin de la ficha
> (`4.294469, -73.559167`) está **~30 m al sur** de las coordenadas que el dueño entregó
> para la web (`4.294732, -73.55911`), y el Plus Code no coincide:
> `7CVR+Q8P` (Google) frente a `67P87CVR+V9` (el que publica la web). En una finca, 30 m
> pueden ser la puerta o el lote de al lado. **Hay que elegir un punto y usarlo en los
> tres sitios** —ficha, mapa de la web y enlace de Waze—. Recomendación: el de la ficha,
> porque es el que Google ya validó y el que sale cuando alguien busca el negocio.

> ⚠️ **El municipio: Google dice Cumaral.** El Plus Code de la ficha es
> `7CVR+Q8P, **Cumaral**, Meta`, igual que OpenStreetMap. La web dice "Restrepo, Meta".
> Para el SEO local eso parte la señal: Google asocia la ficha a Cumaral y la web a
> Restrepo. No es urgente —la FAQ ya dice "límite entre Restrepo y Cumaral" y eso cubre
> las dos búsquedas—, pero conviene saberlo antes de invertir en posicionamiento.

> **Categoría:** `Farmstay` es una granja con alojamiento. Esta casa es una vivienda
> vacacional con piscina y turco. Conviene revisar si `Vacation home rental` o `Cottage`
> describen mejor el producto: la categoría pesa en qué búsquedas apareces.

Acciones del dueño (no son código, ver §7.bis):

1. **Corregir el pin**: business.google.com → Editar perfil → Ubicación → arrastrar el pin
   al punto exacto que se elija (ver la discrepancia de arriba).
2. Completar **horarios** y **fotos**; revisar la **categoría**. El campo sitio web ya
   apunta bien.
3. Pedir reseñas con el enlace de arriba.

> ⚠️ **Corregir el pin NO arregla las rutas.** El pin dice dónde está el negocio; la ruta
> la calcula el grafo de carreteras de Google. Si el acceso no está dibujado en Google
> Maps, seguirá mandando al otro lado del río **aunque el pin esté perfecto**. Eso se
> reporta aparte, con "Editar el mapa → añadir o corregir una carretera", y pasa por
> moderación. Mientras tanto, lo que funciona es lo que ya tiene el sitio: Waze, Plus Code
> y el aviso de no usar Maps en el tramo final.

- [ ] 🔒 **Fotos y categoría de la ficha**: se completan desde la cuenta de Google, no
      desde el código. Requiere que el dueño lo haga.

### 5.2 Reseñas — 🔒 bloqueadas, pero dejarlo listo

- [ ] 🔒 **Sección de testimonios**. **Requiere:** 3 reseñas reales (texto, nombre,
      ciudad, fecha). Prohibido inventar, maquetar placeholders visibles o usar reseñas
      de terceros.
- **No se publica una sección vacía.** El bloque completo (markup + CSS) queda escrito en
  este documento para que, cuando el dueño pegue las tres reseñas, sea una tarea de 15
  minutos y no una de diseño.

> 🚫 **No copiar y pegar las reseñas que aparecen en Google.** Es la tentación obvia y no
> se puede: el contenido de Google Maps está bajo sus términos de servicio, que prohíben
> reutilizarlo fuera de Google, y el texto es de quien lo escribió, no de la casa. Además,
> el mismo texto duplicado en dos sitios no aporta SEO y sí puede restar.
>
> **Lo que sí se puede hacer, y es igual de fácil:**
>
> 1. **Pedirle al mismo huésped que te lo mande por WhatsApp** con permiso para publicarlo.
>    Las palabras son suyas igual, pero ahora te las cede a ti y son tu contenido. Es el
>    camino recomendado.
> 2. **Enlazar a Google** y mostrar la nota como dato ("4,8 · 12 reseñas en Google"), sin
>    reproducir el texto de nadie. Ver los tres niveles abajo.

#### Los tres niveles de llevar reseñas de Google al sitio

| Nivel | Qué es | Coste | Decisión |
| --- | --- | --- | --- |
| **0 · Sello con enlace** | "4,8 · 12 reseñas en Google ↗" apuntando a la ficha. Es un hecho sobre el negocio y un enlace, no contenido copiado | Gratis, cero dependencias | ✅ **Aprobado** (30/11/2026) |
| **1 · Testimonios propios** | El huésped manda el mismo comentario por WhatsApp con permiso. Texto visible, sin JSON-LD | Gratis | ✅ Aprobado, condicionado a material |
| **2 · Sincronización automática** | Places API o widget de pago (Elfsight, Trustindex…) | Cuota mensual o clave de API expuesta; script e iframe de terceros; cookies; y como mucho devuelve 5 reseñas | ❌ **Descartado** |

> **Por qué se descarta el nivel 2.** Sería, de golpe, la pieza más pesada y más frágil de
> toda la web —para mostrar tres comentarios— y reabriría el frente de consentimiento que
> la Fase 2 acaba de cerrar. Además, una clave de API en un sitio estático es pública y la
> factura es del dueño. Si algún día hay 40 reseñas y un dominio propio, se replantea.
>
> **Y lo importante:** las reseñas de Google no necesitan estar en la web para trabajar.
> Su valor es salir con estrellas en Google cuando alguien busca "casa campestre Restrepo".
> Eso ya lo hacen sin tocar el sitio.

- ⚠️ **Nada de `AggregateRating` con reseñas propias.** Google no admite marcado de
  valoración agregada con opiniones que la empresa recoge sobre sí misma: se ignora o se
  penaliza con una acción manual. Los testimonios se publican como **texto visible, sin
  JSON-LD**. El `AggregateRating` solo tendrá sentido cuando existan reseñas en Google,
  Booking o Airbnb, que sí son de terceros.
- **Alternativa mientras no existan:** capturas de conversaciones de WhatsApp con permiso
  del huésped (nombre tapado) **no** sustituyen una reseña, pero sí se pueden publicar
  como "lo que nos escriben" si el dueño lo autoriza.

### 5.3 Tareas de código de la Fase 3

| # | Tarea | Estado | Depende de |
| --- | --- | --- | --- |
| 3.1 | Unificar municipio y `addressLocality` a Cumaral | Ejecutable ya | — |
| 3.2 | Sello de reseñas de Google con enlace (nivel 0) | Ejecutable cuando haya reseñas | Nota y número reales de la ficha |
| 3.3 | Sección de testimonios (§5.2, nivel 1) | 🔒 condicionada | 3 reseñas con permiso escrito |
| 3.4 | Retoque de matrículas en `ParqGal` / `ParqGrid` | Ejecutable ya | — |

> **Sobre el sello (3.2):** los números los da la ficha y **se quedan viejos**. Regla de
> mantenimiento: revisarlos cada tres meses o cuando cambien de forma visible. El markup va
> con un comentario que dice de dónde salen para que nadie los invente.

- [ ] 🔒 **Fotos nuevas**: atardecer de la piscina, exterior/fachada, grupo real.
      **Requiere:** sesión de fotos. Mientras no existan, el sitio usa las 15 actuales.
- [ ] 🔒 **Retoque de `ParqGal.webp` / `ParqGrid.webp`**: las fotos del parqueadero
      muestran matrículas legibles de dos vehículos y maleza en el borde. **No requiere
      sesión nueva**, solo difuminar las placas y recortar. Hasta entonces, esa foto es
      la última del carrusel (§2.5).

**Fuera del alcance por decisión del dueño (30/11/2026):** Instagram y RNT. La cuenta de
Instagram la creará él más adelante y el RNT no existe todavía. La página queda lista para
recibirlos: cuando lleguen son tres líneas de HTML cada uno (§7.bis).

> **Decisión sobre el icono de Instagram:** no se añade con el enlace vacío. Un icono que
> no lleva a ningún sitio es peor que no tenerlo: el visitante lo pulsa, no pasa nada, y
> para un lector de pantalla es un enlace sin destino.

---

## 6. FASE 4 — Analítica — ⏸️ EN ESPERA POR DECISIÓN DEL DUEÑO

> **Decisión del dueño (30/11/2026): la analítica se deja para más adelante.** El ID
> `G-SLT174Z8K8` está entregado y la tarea está lista para ejecutarse cuando quiera, pero
> no se activa ahora. Consecuencia que conviene tener presente: **mientras no haya
> analítica no se puede medir ninguna de las mejoras de las fases 1, 2 y 3.** Se puede
> seguir, pero se avanza a ciegas.

- [ ] **GA4 real**: el dueño entrega `G-SLT174Z8K8` el 29/11/2026. Sustituir
      `GA_MEASUREMENT_ID = 'G-XXXXXXXXXX'` en `js/analytics.js`. A partir de ahí la guarda
      `indexOf('XXXX')` deja de aplicar y la etiqueta se carga **solo tras consentimiento**.
      El evento `click_whatsapp` con `data-cta` ya está escrito y empieza a registrar.

> ⚠️ **Al activar el ID vuelve el aviso de cookies.** La lógica de §2.6 está hecha justo
> para eso: sin ID no se muestra, con ID sí. Pero el CSS que lo coloca por encima de la
> barra móvil (`html.has-banner .cookie-banner { bottom: 96px }`) **nunca se ha visto en
> producción**, porque el aviso nunca ha llegado a mostrarse. Activar GA4 y verificar el
> aviso van en el **mismo commit**, con capturas a 390 y 1440 px comprobando que el precio
> de la banda y el CTA de la barra móvil siguen visibles.

- [ ] 🔒 **Página de privacidad** (`/privacidad/` y `/en/privacy/`) y enlace desde el
      banner de cookies y el footer. **Requiere:** texto legal.

> **La única combinación que conviene evitar** es activar analítica y no tener política de
> privacidad. Con GA4 y el banner activos el sitio recoge datos y no dice qué hace con
> ellos. No hace falta un abogado: hace falta un texto de diez líneas —qué se recoge, para
> qué, cómo se borra y a quién se escribe—. Es deuda que crece con cada visita.

- [ ] 🔒 **Eventos adicionales** (clic en tarjeta, apertura de FAQ, scroll 75 %):
      solo después de que GA4 esté activo y validado.

---

## 7. Datos pendientes del dueño

Bloquean texto que **no debe escribirse** hasta tenerlos:

| Dato | Dónde iría | Bloquea |
| --- | --- | --- |
| Hora de check-in / check-out | Condiciones de reserva | 1.5 (ampliación) |
| Abono / anticipo (%) | Condiciones de reserva | 1.5 (ampliación) |
| Política de cancelación | Condiciones de reserva | 1.5 (ampliación) |
| Métodos de pago | Condiciones de reserva | 1.5 (ampliación) |
| Mascotas (sí/no, condiciones) | Condiciones de reserva | 1.5 (ampliación) |
| Normas de ruido / hora de silencio | Condiciones de reserva | 1.5 (ampliación) |
| Política de eventos: aforo máximo, hora de música, cargo por invitados externos | FAQ 6 y Condiciones | 1.6.b, 1.5 |
| Distancia y tiempo a Villavicencio / Bogotá / aeropuerto | Hero o panel "Cómo llegar" | 1.4, 2.3 |
| ~~Coordenadas del punto~~ | — | ✅ `4.294732, -73.55911` (29/11/2026) |
| ~~Plus Code~~ | Panel "Cómo llegar" | ✅ `67P87CVR+V9` |
| ~~Enlace de Waze~~ | Panel "Cómo llegar" | ✅ derivado de las coordenadas |
| ~~Referencia del acceso~~ | Panel "Cómo llegar" | ✅ carteles "VILLA PECAS" con flechas |
| ~~Tiempo desde Bogotá~~ | Panel "Cómo llegar" | ✅ ≈4 h entre semana por Usme |
| ~~Municipio~~ | Copy y JSON-LD | ✅ se conserva "Restrepo, Meta" (límite exacto) |
| **Minutos desde Villavicencio** | Panel "Cómo llegar" | 2.3 (opcional; si falta, se omite la línea) |
| ~~Imagen del mapa~~ | Panel "Cómo llegar" | ✅ `assets/optimizado/mapa.webp` (`cab032a`) |
| ~~ID de medición GA4~~ | `js/analytics.js` | ✅ `G-SLT174Z8K8` (29/11/2026) |
| ~~Ficha de Google Business Profile~~ | Enlaces del sitio | ✅ `maps.app.goo.gl/ofQUxy6DdyAtssn78` |
| Texto legal de privacidad | Página de privacidad | 6 |
| **3 reseñas reales** (texto, nombre, ciudad, fecha) | Sección de testimonios | 5.2 |
| **URL de Instagram** (cuando exista la cuenta) | Footer | 5 |
| **RNT** | Footer | 5 |
| **Fotos nuevas** (sesión) | Hero y galería | 5 |

Las filas marcadas con ~~tachado~~ ya están entregadas y no bloquean nada.

---

## 7.bis Acciones del dueño que no son código

Cosas que ningún implementador puede hacer por él y que desbloquean más que varias
tareas juntas:

| # | Acción | Dónde | Por qué importa |
| --- | --- | --- | --- |
| 1 | **Corregir el pin de la ficha** a `4.294732, -73.55911` | business.google.com → Editar perfil → Ubicación | Es lo que usa el botón "Cómo llegar" de Google. Hoy manda al otro lado del río |
| 2 | **Reportar la carretera de acceso** | Google Maps → menú → Editar el mapa → añadir o corregir carretera | Arreglar el pin no arregla las rutas; esto sí, con el tiempo |
| 3 | **Completar la ficha**: categoría, horarios, teléfono y **sitio web** | business.google.com | El campo web es tráfico gratis que hoy no se está usando |
| 4 | **Pedir 3 reseñas** con el enlace directo | `g.page/r/Ce7ktzIIsV-dECE/review` | Desbloquea la tarea de mayor impacto comercial que queda |
| 5 | **Crear el RNT** — ⏸️ aplazado por el dueño (30/11) | Cámara de Comercio del Meta | Obligatorio en Colombia y argumento de confianza |
| 6 | **Crear la cuenta de Instagram** — ⏸️ aplazado por el dueño (30/11) | — | Hoy el sitio no tiene ninguna red social enlazada |

> **Sobre el orden:** la acción 1 tarda cinco minutos y la 4 depende de que los huéspedes
> respondan. Empieza por las dos primeras y por la 4; la 5 tarda semanas de trámite y
> conviene arrancarla en paralelo.
| RNT | Footer | 5 |
| URL de Instagram / Facebook | Footer | 2.7, 5 |
| Ficha de Google Business Profile | Footer | 5 |
| Historia del dueño (nombre, desde cuándo, por qué la villa) | `#nosotros` | 1.7 (ampliación) |
| ¿Hay WiFi? ¿Aire acondicionado? ¿Toallas? | Condiciones / FAQ | 1.5, 1.6 |

---

## 8. Verificación obligatoria antes de commitear

La verificación es un script, no una lista de comandos copiados a mano: en Windows con
PowerShell los heredoc de bash no se ejecutan.

```bash
python scripts/verify.py
```

`scripts/verify.py` comprueba, en las dos páginas:

1. `lang` correcto, **un solo `<h1>`**, 3 `alternate`, 1 `canonical`.
2. Dos bloques JSON-LD con los tipos `LodgingBusiness` y `FAQPage`.
3. **13** enlaces `wa.me` por página, todos con `?text=` y el número `573108137862`.
4. Ningún `>Desde<` ni `Desde $` (ES) / `>From<` ni `From COP` (EN).
5. La cadena "sin mínimo" / "no minimum" presente al menos una vez.
6. Cada aparición de `$60.000` / `COP $60,000` va acompañada de "22" en la misma frase
   (equivalencia condicionada, nunca tarifa suelta).
7. Las 7 respuestas visibles del FAQ coinciden carácter por carácter con el `FAQPage`.
8. El total `$1.320.000` / `COP $1,320,000` aparece en los seis puntos de §3.1.c.
9. `style.css` con llaves balanceadas; `js/main.js` y `js/analytics.js` con sintaxis válida
   (`node --check`).
10. Todo `<img>` tiene `alt` no vacío.

El script imprime `OK`/`FALLA` por comprobación y devuelve código de salida ≠ 0 si algo
falla. **Un commit no se hace con el script en rojo**, salvo que la comprobación
corresponda a una tarea aún no ejecutada (el script lo dice en el mensaje).

**Y a ojo, en navegador:**

- [ ] 1440 px y 360 px: nada desborda en horizontal (`scrollWidth == clientWidth`).
- [ ] Móvil: navbar con logo · bandera · hamburguesa; barra fija abajo.
- [ ] **Primera visita sin aceptar nada**: el precio y el CTA se ven (§2.6).
- [ ] Teclado: Tab recorre hero → nav → tarjetas → FAQ → contacto.
- [ ] `prefers-reduced-motion`: sin animaciones de entrada.
- [ ] Ambas versiones: cambiar de idioma mantiene la sección (anclas idénticas).

---

## 9. Convención de commits

Formato: `tipo(alcance): descripción en imperativo, sin punto final`.

Tipos: `feat`, `fix`, `style`, `docs`, `refactor`, `seo`, `perf`.

Ejemplos válidos:

```
feat(rates): fija la tarifa y elimina el "desde"
fix(i18n): corrige el mensaje de WhatsApp de las tarjetas en inglés
seo(sitemap): añade sitemap.xml con los pares hreflang
```

Reglas:

- Un commit por tarea del roadmap (**1.1**, **1.2**, …).
- Si una tarea toca las dos versiones, van en el mismo commit.
- `git add ROADMAP.md` cuando el documento se actualice.
- **No** hacer merge a `main` sin que el dueño lo pida explícitamente.

---

## 10. Orden de ejecución

### Fase 1 — ✅ hecha

1.2 → 1.1 → 1.4 → 1.6 → 1.3 → 1.7, y 1.5 retirada. Publicada en `main` y desplegada.

### Fase 2 — ✅ hecha salvo 2.3, que ahora es la tarea viva

2.6 → 2.7 → 2.1 → 2.2 → 2.4 → 2.5, en ese orden. Publicada en `main` (`d377f2d`) y
desplegada. La 2.4 necesitó una segunda pasada (`1ab2432`) porque la primera versión no
cumplía el criterio de legibilidad.

**2.3 es lo siguiente que hay que hacer**, y el orden es:

1. El dueño confirma la opción **A / B / C** de §2.3.a. Sin eso no se empieza.
2. El dueño entrega los cuatro datos de §2.3.d.
3. Se implementa el panel y, si es la opción A, se reescribe el FAQ 2 (§2.3.c).
4. `python scripts/verify.py` en 48/48 y revisión visual a 360 px.

### Fase 3 — después, bloqueada por datos del dueño

No hay tareas de código que se puedan ejecutar ya: reseñas, fotos nuevas, RNT, ficha de
Google, Instagram y la página de privacidad dependen de material que solo puede entregar
el dueño (§5, §6 y §7). **Lo primero que desbloquea casi todo es el ID de GA4**, porque
sin analítica no se puede medir ninguna mejora posterior.

---

## 11. Cambios de esta revisión

Resumen de lo que se corrigió y se añadió, para que el dueño pueda auditar el documento.

**Contradicciones corregidas**

1. **§1.1 · nota de la banda de tarifa.** Decía *"Pagas solo por las personas que vienen"*,
   que promete precio proporcional — prohibido por §0. Sustituida por una redacción de
   casa completa + "sin mínimo de personas ni de noches".
2. **§1.1 · objetivo de la tarea.** Decía "precio por persona"; ahora dice "la casa
   completa", coherente con la cifra protagonista de §0.
3. **§1.1 · nota de contacto en inglés.** Empezaba con *"High-season rate per person"*,
   que contradecía el modelo. Reescrita sobre la casa completa.
4. **§1.6 · motivo.** Afirmaba que el FAQ era "incorrecto con el modelo real (por
   persona)". Con el modelo validado la respuesta es correcta pero incompleta. Cambia el
   motivo y cambia el orden de ejecución.
5. **§8 · criterio de verificación.** Exigía que `$60.000` **no apareciera** en el HTML,
   mientras §1.1 y §1.6 mandaban publicarlo. Ahora se comprueba que solo aparezca
   condicionado a las 22 plazas.

**Tareas nuevas**

6. **§0.1** — prohibición explícita de la tabla de precios por tamaño de grupo y de la
   frase "pagas solo por las personas que vienen". Se evaluó la tabla y se descartó:
   fijaría un precio proporcional que el dueño no autoriza.
7. **§0.3** — tabla de trazabilidad informe → decisión → tarea, y lista de lo descartado.
8. **§1.3.b** — "Cotizar este espacio" → "Consultar disponibilidad" en las 6 tarjetas.
9. **§1.4.b** — jerarquía tipográfica del hero: el *claim* pasa de 16 px a ≥ 20 px
   (128 px de marca contra 16 px de propuesta era el peor desequilibrio de la página).
10. **§1.6.b** — reescritura de las respuestas 5 (agua caliente) y 6 (fiestas).
11. **§1.7** — "La casa es toda tuya": sustituye el copy genérico de `#nosotros` por
    argumentos verificables.
12. **§2.4** — `og-image` con marca, claim y tarifa (hoy es una foto sin logo: es lo que
    ve quien recibe el enlace por WhatsApp).
13. **§2.5** — orden de la galería y ampliación con `<dialog>` nativo.
14. **§2.6** — el aviso de cookies tapa el precio y desactiva la barra móvil; se corrige
    y se deja de pedir consentimiento mientras no haya etiqueta que consentir.
15. **§2.7** — `id="precios"`, etiquetas de navegación unificadas y `tel:` en el footer.
16. **§5** — retoque de matrículas en las fotos del parqueadero; requisitos de reseñas,
    GBP, Instagram y RNT más explícitos.
17. **§7** — datos pendientes ampliados: política de eventos, historia del dueño, WiFi,
    aire acondicionado, toallas, redes sociales y ficha de Google.
18. **§8** — la verificación pasa a ser `scripts/verify.py` ejecutable (la versión
    anterior usaba heredoc de bash, que no corre en PowerShell).

**Sin cambios** (siguen como estaban): arquitectura bilingüe, reglas de implementación
1–7, §1.2, §1.5, §2.1, §2.2, §2.3, §3 bloqueada, §6 bloqueada, §9.

---

## 12. Historial de ejecución

### Fase 1 — cerrada y desplegada (27/11/2026)

| Commit | Qué hizo |
| --- | --- |
| `4dbe78d` | Elimina el "Desde" del precio en las dos versiones (§1.2) |
| `d2137de` | Banda de tarifa con casa completa y equivalente condicionado (§1.1) |
| `05fa73f` | Hero reescrito y jerarquía tipográfica (§1.4) |
| `05564d8` | Mensajes de WhatsApp unificados y etiqueta de tarjetas (§1.3) |
| `0fd1e22` | `#nosotros` con argumentos verificables (§1.7) |
| `2d7cfd4` | Bloque de condiciones (§1.5) — **retirado después** |
| `92289b9` | FAQ de precio, agua caliente y fiestas (§1.6) |
| `75b1822` | `text-wrap: pretty` en la descripción del hero (insuficiente, ver abajo) |
| `7a43684` | Re-codifica los 26 enlaces de WhatsApp (venían doblemente codificados) |
| `7a562c7` | Retira la sección de condiciones, diferida a Fase 3 |
| `80abb20` | `#nosotros` usa `SHumedGal.webp` en lugar del río |
| `4b02171` | Cierra la viuda del hero y el "2 2" del eyebrow |
| `bf96572` | Merge de la Fase 1 a `main` |
| `f3c3d90` | `_config.yml`: excluye `ROADMAP.md` y `scripts/` del sitio publicado |

**Incidencias registradas** (para no repetirlas):

1. **Enlaces de WhatsApp doblemente codificados.** `quote()` se aplicó sobre una cadena
   ya codificada: los 26 enlaces abrían WhatsApp con `%20` y `%2C` en crudo. El gate no
   lo detectaba porque solo comprobaba que existiera `text=`; se añadió la comprobación
   (`97cd9e6`).
2. **`text-wrap: pretty` no resolvió la viuda.** El commit `75b1822` afirmaba haberla
   cerrado y no era cierto: a 1440 px seguía quedando "de 22." sola. Se arregló acortando
   la frase (`4b02171`). Lección: un cambio tipográfico se verifica mirando, no asumiendo.
3. **La sección de condiciones se publicó y hubo que retirarla.** Repetía precio,
   exclusividad y mínimos, y su título prometía un contrato inexistente. Queda diferida a
   Fase 3 con requisito explícito (§1.5).
4. **`ROADMAP.md` iba a quedar público** en `/ROADMAP.md` al mergear, con la estrategia de
   negociación dentro. Se excluyó con `_config.yml` y se verificó el 404 en producción.

### Fase 2 — cerrada y desplegada (29/11/2026)

| Commit | Qué hizo |
| --- | --- |
| `dc0f136` | Deja de pedir consentimiento mientras no haya etiqueta (§2.6) |
| `bdb747f` | `id="precios"`, menú coherente y teléfono directo (§2.7) |
| `ebd6108` | `sitemap.xml` con las dos versiones y sus alternates (§2.1) |
| `4f87cc0` | `robots.txt` apuntando al sitemap (§2.2) |
| `c172ee8` | Primera `og-image` con marca, claim y tarifa (§2.4) |
| `92e2e09` | Galería reordenada y ampliación con `<dialog>` nativo (§2.5) |
| `d314907` | Corrige el gate, que fallaba en inglés por una etiqueta hardcodeada |
| `1ab2432` | Segunda pasada de la `og-image`: tres líneas grandes y tarifa en blanco |
| `5c736d2` | El enlace de llamada anuncia el número, no solo "Llamar" |
| `d377f2d` | Merge de la Fase 2 a `main` |

**Incidencias registradas:**

1. **Tercer fallo del gate.** La comprobación de navegación exigía la etiqueta `"INICIO"`
   en el navbar de las dos páginas, así que marcaba en rojo la versión inglesa teniendo el
   menú correcto. Lo detectó el implementador y lo documentó en el commit en vez de añadir
   `INICIO` al navbar inglés, que habría sido el parche equivocado. Corregido en `d314907`.
   Es el tercer agujero de `verify.py` en dos fases (antes: codificación de WhatsApp y
   ausencia de comprobación de `#condiciones`): **el gate hay que desconfiar de él.**
2. **La `og-image` no cumplió a la primera.** Pasó la especificación (tamaños, colores,
   capas) pero no el criterio real: en la miniatura de 300 px de WhatsApp solo se leía la
   marca. Los tamaños de 30/38/42 px salieron del prompt del consultor, no del
   implementador. Segunda pasada en `1ab2432` con tres líneas grandes y contraste medido
   sobre el fondo real (5,96:1 / 7,54:1 / 7,21:1).
3. **Lección repetida:** una tarea de imagen o tipografía no se cierra porque el código
   sea correcto, se cierra cuando alguien la mira al tamaño al que se va a usar.

### Ronda de redacción del dueño — desplegada (29/11/2026, `5d22731`)

Rama `fix/ronda-owner-1`. Gate en 48/48 después de todos los cambios.

| Commit | Qué cambió |
| --- | --- |
| `f4eab3d` | Hero con foto de fachada (`Hero.webp` reemplazada, mismo nombre) y encuadre móvil |
| `5c846a0` | El "22" del eyebrow crece y pesa más |
| `286e336` | **Retira las FAQ de agua caliente y de limpieza** (de 7 a 5) |
| `eede242` | Redacción comercial de las seis tarjetas del grid |
| `a1a1ad5` | "Nosotros" cuenta la casa entera |
| `e16d300` | **La banda deja de anunciarse como "temporada alta"** (eyebrow → `TARIFA`) |
| `01fc438` | **"Villa" como sustantivo pasa a "casa campestre"** (el negocio sigue siendo Villa Pecas) |
| `006dfb9` | Las fotos de las tarjetas dejan de recortarse |
| `cd6aacf` | El velo del hero pasa a banda lateral |

**Consecuencias para este documento:**

- Donde el roadmap dice "villa" como sustantivo, el sitio dice ahora "casa campestre".
  El nombre del negocio y los `id` no cambian.
- La tarifa ya no se presenta como "de temporada alta": es **la tarifa**. La negociación
  de temporada baja sigue existiendo en el texto, pero sin etiquetar la banda.
- El FAQ tiene **5 preguntas**, no 7. El `FAQPage` del JSON-LD se ajustó al mismo número.
- Se añadió `img/` a `exclude` de `_config.yml`: las fotos originales pesan varios MB y no
  deben publicarse.
- `scripts/verify.py` cambió la cadena del *claim* inglés (`A whole house with pool`), que
  es correcto: el cambio de vocabulario es deliberado.

### Decisiones del dueño — 29/11/2026

- **Se publica la ubicación exacta.** Coordenadas `4.294732, -73.55911`, Plus Code
  `67P87CVR+V9`. Autorización explícita para invertir la regla de §0 que mantenía la
  dirección fuera del sitio. Motivo: Google Maps manda a los huéspedes al otro lado del
  río y el coste de las llegadas perdidas supera el de publicar el punto.
- **Se añade el aviso de Google Maps en el FAQ 2** (§2.3.d): "no uses Maps para el tramo
  final".
- **Mecanismo del mapa: imagen estática enlazada a Waze** (§2.3.c). Se descarta el
  `iframe`.
- **El destino en Waze se guarda como** `Villa Pecas – vía Restrepo/Cumaral`, no como un
  municipio suelto.
- **El copy conserva "Restrepo, Meta"** aunque el punto esté justo en el límite y OSM lo
  asigne a Cumaral: es el municipio conocido y el dueño lo prefiere.

### Fase 3 — pendiente

Bloqueada por material del dueño. Ver §5, §6 y §7.
