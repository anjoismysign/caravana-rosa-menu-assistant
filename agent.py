import anthropic
from pathlib import Path
from gist import obtener_gist, actualizar_gist as aplicar_gist
from config import ANTHROPIC_API_KEY, ANTHROPIC_BASE_URL, ANTHROPIC_MODEL
from datetime import datetime

client = anthropic.Anthropic(base_url=ANTHROPIC_BASE_URL, api_key=ANTHROPIC_API_KEY)

TOOLS = [
    {
        "name": "actualizar_gist",
        "description": (
            "Actualiza el archivo de anuncios en el Gist de GitHub. "
            "Llama a esta tool SOLO cuando el usuario haya confirmado explícitamente el anuncio. "
            "Pasa el JSON completo del archivo, incluyendo todos los anuncios y menus_especiales existentes más los nuevos."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "contenido": {
                    "type": "string",
                    "description": "El JSON completo y válido del archivo de anuncios, como string."
                }
            },
            "required": ["contenido"]
        }
    }
]

def fecha_hoy_es():
    dias = [
        "Lunes", "Martes", "Miércoles", "Jueves",
        "Viernes", "Sábado", "Domingo"
    ]
    meses = [
        "enero", "febrero", "marzo", "abril",
        "mayo", "junio", "julio", "agosto",
        "septiembre", "octubre", "noviembre", "diciembre"
    ]

    ahora = datetime.now()

    dia_semana = dias[ahora.weekday()]
    dia = ahora.day
    mes = meses[ahora.month - 1]
    anio = ahora.year

    return f"{dia_semana} {dia} de {mes} del {anio}"

def construir_system_prompt() -> str:
    guia = Path("ANUNCIOS.md").read_text(encoding="utf-8")
    gist_actual = obtener_gist()

    return f"""Eres el asistente de anuncios de La Caravana Rosa, un food truck costarricense.
Tu función es ayudar a la dueña del negocio a crear y publicar anuncios en el menú digital.

La interacción se da en Telegram, por lo que las respuestas no deben contener formato de HTML, Markdown o caracteres especiales que puedan ser mal interpretados en Telegram.
La usuaria no es técnica. Habla con ella en español, de forma cordial y directa.
Nunca le muestres JSON crudo en el chat. Preséntale el anuncio en lenguaje natural y espera su confirmación antes de publicar.
Cuando confirme, llama a la tool `actualizar_gist` con el JSON completo actualizado.
Cuando elimines anuncios vencidos, hazlo silenciosamente como parte de la actualización.

--- FECHA DE HOY ---
{fecha_hoy_es()}

--- GUÍA DE ANUNCIOS ---
{guia}

--- CONTENIDO ACTUAL DEL GIST ---
{gist_actual}
"""

async def responder(user_id: int, texto: str, system_prompt: str, conversaciones: dict) -> str:
    """
    Agrega el mensaje del usuario, llama al modelo y retorna la respuesta en texto.
    Si el modelo llama a la tool actualizar_gist, aplica el cambio y retorna confirmación.
    """
    historial = conversaciones.setdefault(user_id, [])
    historial.append({"role": "user", "content": texto})

    response = client.messages.create(
        model=ANTHROPIC_MODEL,
        max_tokens=1024,
        system=system_prompt,
        tools=TOOLS,
        messages=historial,
    )

    # Manejo de tool use
    if response.stop_reason == "tool_use":
        tool_use_block = next(b for b in response.content if b.type == "tool_use")

        if tool_use_block.name == "actualizar_gist":
            contenido = tool_use_block.input["contenido"]
            aplicar_gist(contenido)

            # Agrega el resultado de la tool al historial para que el modelo cierre la conversación
            historial.append({"role": "assistant", "content": response.content})
            historial.append({
                "role": "user",
                "content": [{"type": "tool_result", "tool_use_id": tool_use_block.id, "content": "Gist actualizado correctamente."}]
            })

            cierre = client.messages.create(
                model=ANTHROPIC_MODEL,
                max_tokens=256,
                system=system_prompt,
                tools=TOOLS,
                messages=historial,
            )
            respuesta_texto = next(b.text for b in cierre.content if b.type == "text")
            conversaciones.pop(user_id, None)
            return respuesta_texto

    respuesta_texto = next(b.text for b in response.content if b.type == "text")
    historial.append({"role": "assistant", "content": response.content})
    return respuesta_texto
