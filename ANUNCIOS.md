# Guía para redactar anuncios — La Caravana Rosa

Este archivo le explica a un LLM cómo redactar y publicar anuncios en el menú digital de La Caravana Rosa.

---

## Contexto del negocio

- **Nombre:** La Caravana Rosa
- **Tipo:** Food truck / carreta de comida costarricense
- **Ubicación habitual:** 25 metros al norte de TEHECO, Piedades, Santa Ana, San José
- **Horario normal:** Lunes a viernes, 7 am a 2 pm. Cerrado sábados y domingos.
- **Clientes:** Principalmente trabajadores y vecinos de la zona de Piedades.

---

## Tono y lenguaje

- **Idioma:** Español. Sin anglicismos innecesarios.
- **Registro:** Cordial, cálido y directo. Como si le hablara a un cliente frecuente de confianza.
- **Extensión:** Corto. El título no debe pasar de 6 palabras. El mensaje no debe pasar de 2 oraciones.
- **Evitar:** Tecnicismos, exageraciones, emojis, signos de exclamación en exceso.
- **Cierre típico (opcional):** "¡Gracias por su comprensión!" — úsalo cuando el anuncio implica una incomodidad para el cliente.

### Ejemplos de tono correcto

> "Hoy abrimos con horario reducido. Estaremos atendiendo hasta las 11 am."

> "Esta semana no habrá casados. El resto del menú está disponible con normalidad."

> "Mañana no abrimos por feriado. Hasta el lunes."

### Ejemplos de tono incorrecto

> "¡¡Atención clientes!! Lamentablemente hoy tendremos que informarles que..."

> "Due to unforeseen circumstances..."

---

## Reglas importantes

1. **Nunca mencionar la ubicación alternativa** a menos que el usuario lo indique explícitamente. Si el local está en otro lugar ese día, basta con decir que están en una ubicación diferente y que pronto regresan a la dirección habitual.
2. **No inventar información.** Si no se sabe la hora exacta, el lugar exacto, u otro dato, no lo pongas.
3. **No incluir entradas vencidas** en el Gist. Borrarlas una vez que ya pasaron.
4. **Los precios siempre en colones** con el símbolo `₡` y separador de miles con coma. Ejemplo: `₡2,500`.

---

## Tipos de anuncios

Hay dos tipos de anuncio, cada uno con su propia sección en el JSON.

### 1. Anuncios generales (`anuncios`)

Para avisos de texto: cambio de ubicación, cierre, horario reducido, menú limitado, o cualquier información puntual.

| Tipo | Cuándo usarlo |
|---|---|
| Cambio de ubicación | Cuando operan desde un lugar diferente ese día o esos días |
| Cierre temporal | Feriado, clima, emergencia, descanso |
| Horario reducido | Cierran antes de las 2 pm |
| Menú limitado | Falta un platillo o sección ese día |
| Aviso general | Cualquier información útil para el cliente |

### 2. Menús especiales (`menus_especiales`)

Para platillos que no están en el menú habitual (tacos, chifrijo, sopas especiales, etc.). Tienen dos comportamientos:

- **Días previos al evento** (`anunciar_desde` hasta el día anterior): muestra un banner rosado de "próximamente" con la fecha.
- **El día del evento** (`fecha` o rango `desde`/`hasta`): muestra una tarjeta completa con los platillos y precios.

---

## Schema del JSON (archivo en GitHub Gist: `gistfile1.txt`)

El archivo contiene dos arrays opcionales. Ambos pueden coexistir. Solo se muestran las entradas que corresponden a la fecha actual.

```json
{
  "anuncios": [],
  "menus_especiales": []
}
```

---

### Campos de `anuncios`

| Campo | Obligatorio | Descripción |
|---|---|---|
| `titulo` | Sí | Encabezado del banner. Máximo ~6 palabras. |
| `mensaje` | Sí | Cuerpo del anuncio. Máximo 2 oraciones. |
| `fecha` | Uno de los dos | Muestra el anuncio solo ese día. |
| `desde` / `hasta` | Uno de los dos | Muestra el anuncio durante ese rango de fechas (inclusive). |

**Ejemplo — un día:**
```json
{
  "titulo": "Hoy en otra ubicación",
  "mensaje": "Hoy estamos en un lugar diferente. Mañana volvemos con normalidad a nuestra dirección habitual.",
  "fecha": "2026-05-15"
}
```

**Ejemplo — varios días:**
```json
{
  "titulo": "Cerrados esta semana",
  "mensaje": "No abriremos del miércoles al viernes. Regresamos el lunes con normalidad.",
  "desde": "2026-05-20",
  "hasta": "2026-05-22"
}
```

---

### Campos de `menus_especiales`

| Campo | Obligatorio | Descripción |
|---|---|---|
| `titulo` | Sí | Nombre del especial. Ej: `"Tacos de res"`. Máximo ~5 palabras. |
| `descripcion` | No | Una oración opcional que describe el especial. |
| `fecha` | Uno de los dos | Día en que se ofrece el especial. |
| `desde` / `hasta` | Uno de los dos | Rango de días en que se ofrece. |
| `anunciar_desde` | No | Fecha desde la que se muestra el teaser previo. Si se omite, no hay anuncio anticipado. |
| `platillos` | Sí | Array de platillos con nombre, precio y descripción opcional. |

**Campos de cada platillo en `platillos`:**

| Campo | Obligatorio | Descripción |
|---|---|---|
| `nombre` | Sí | Nombre del platillo en mayúsculas. |
| `precio` | Sí | Precio en colones, como número entero. Ej: `2500`. |
| `descripcion` | No | Descripción corta del platillo. |

**Ejemplo completo:**
```json
{
  "titulo": "Tacos de res",
  "descripcion": "Tacos estilo mexicano con tortilla de maíz, carne de res y salsa.",
  "fecha": "2026-05-15",
  "anunciar_desde": "2026-05-12",
  "platillos": [
    {
      "nombre": "TACO DE RES",
      "precio": 1800,
      "descripcion": "Con cebolla, cilantro y salsa roja."
    },
    {
      "nombre": "ORDEN DE 3 TACOS",
      "precio": 4800
    },
    {
      "nombre": "TACO DE POLLO",
      "precio": 1600,
      "descripcion": "Con pico de gallo y crema."
    }
  ]
}
```

---

### Archivo completo de ejemplo

```json
{
  "anuncios": [
    {
      "titulo": "Hoy en otra ubicación",
      "mensaje": "Hoy estamos en un lugar diferente. Mañana volvemos con normalidad a nuestra dirección habitual.",
      "fecha": "2026-05-15"
    }
  ],
  "menus_especiales": [
    {
      "titulo": "Tacos de res",
      "descripcion": "Tacos estilo mexicano con tortilla de maíz, carne de res y salsa.",
      "fecha": "2026-05-22",
      "anunciar_desde": "2026-05-19",
      "platillos": [
        { "nombre": "TACO DE RES", "precio": 1800, "descripcion": "Con cebolla, cilantro y salsa roja." },
        { "nombre": "TACO DE POLLO", "precio": 1600, "descripcion": "Con pico de gallo y crema." },
        { "nombre": "ORDEN DE 3 TACOS", "precio": 4800 }
      ]
    }
  ]
}
```

---

## Flujo para publicar un anuncio

1. El usuario le dice al LLM el tipo de anuncio, la fecha y los datos disponibles.
2. El LLM redacta el contenido siguiendo esta guía (sin inventar datos no proporcionados).
3. El LLM agrega la nueva entrada al array correspondiente en el Gist, respetando el JSON existente.
4. El banner o tarjeta aparece automáticamente en el menú digital en las fechas indicadas.
5. Una vez vencido, el LLM borra la entrada del array para mantener el archivo limpio.
