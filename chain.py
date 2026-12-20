"""Arma la cadena LCEL con LangChain, reintentos automáticos y ejecución asíncrona.

Flujo: texto → prompt → modelo (con AnalisisTecnico) → resultado o None si falla.
"""

import logging  # Registra mensajes de éxito y error en consola
from pydantic import ValidationError  # Error que lanza Pydantic si el esquema no cumple las reglas
from langchain_core.exceptions import OutputParserException  # Error de LangChain al parsear la salida
from langchain_core.prompts import ChatPromptTemplate  # Plantilla modular de mensajes (sin f-strings)
from langchain_core.runnables import RunnableLambda  # Convierte una función común en pieza compatible con |
from langchain_openai import ChatOpenAI  # Cliente de OpenAI para LangChain
from langchain_anthropic import ChatAnthropic  # Cliente de Anthropic para LangChain

from config import settings
from schemas import AnalisisTecnico

logger = logging.getLogger(__name__)

# 1) PROMPT: arma los mensajes que recibe el modelo.
#    {texto} es un hueco que se completa al invocar la cadena (como `${texto}` en JS).
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "Sos un analista técnico experto. Leé el texto provisto y extraé las "
            "tecnologías mencionadas, el nivel de criticidad (baja, media o alta) "
            "y un resumen técnico en una o dos oraciones.",
        ),
        ("human", "{texto}"),
    ]
)


def extractor_falso(_mensajes) -> AnalisisTecnico:
    """Devuelve un AnalisisTecnico fijo para probar sin API key ni consumo de tokens."""
    return AnalisisTecnico(
        tecnologias=["FastAPI", "Redis", "PostgreSQL"],
        nivel_de_criticidad="alta",
        resumen_tecnico=(
            "API con caché en Redis y persistencia en PostgreSQL; "
            "cuello de botella en conexiones concurrentes."
        ),
    )


# 2) MODELO: elige el proveedor configurado en .env y exige salida con AnalisisTecnico.
def crear_extractor():
    """Crea el extractor según LLM_PROVIDER (openai, anthropic o mock)."""
    proveedor = settings.llm_provider.strip().lower()

    if proveedor == "openai":
        api_key = (
            settings.openai_api_key.get_secret_value()
            if settings.openai_api_key
            else None
        )
        modelo = ChatOpenAI(
            model=settings.openai_model,
            api_key=api_key,
            temperature=0,
        )
        return modelo.with_structured_output(AnalisisTecnico)

    if proveedor == "anthropic":
        api_key = (
            settings.anthropic_api_key.get_secret_value()
            if settings.anthropic_api_key
            else None
        )
        modelo = ChatAnthropic(
            model=settings.anthropic_model,
            api_key=api_key,
            temperature=0,
        )
        return modelo.with_structured_output(AnalisisTecnico)

    # Modo mock por defecto: usa la función falsa sin llamar a ninguna API externa
    return RunnableLambda(extractor_falso)


# 3) CADENA Y REINTENTOS: conecta prompt | extractor con hasta 3 intentos si falla la validación.
def crear_cadena(extractor=None):
    """Construye la cadena LCEL (prompt | extractor) con política de reintentos."""
    modelo_extractor = extractor or crear_extractor()

    # Si el JSON viene mal formado o incompleto, reintenta hasta 3 veces automáticamente
    extractor_resiliente = modelo_extractor.with_retry(
        retry_if_exception_type=(ValidationError, OutputParserException),
        stop_after_attempt=3,
    )

    return prompt | extractor_resiliente


# 4) EJECUCIÓN ASÍNCRONA: corre la cadena sin bloquear y captura fallos irrecuperables.
async def process_text(texto: str, cadena=None) -> AnalisisTecnico | None:
    """Analiza un texto técnico de forma asíncrona y devuelve AnalisisTecnico o None si falla."""
    pipeline = cadena or crear_cadena()

    try:
        logger.info("Iniciando extracción y validación del texto técnico...")
        resultado = await pipeline.ainvoke({"texto": texto})
        logger.info(
            "Validación exitosa: %d tecnologías detectadas (criticidad=%s).",
            len(resultado.tecnologias),
            resultado.nivel_de_criticidad,
        )
        return resultado
    except Exception as error:
        logger.error(
            "Error irrecuperable al procesar el texto tras los reintentos: %s",
            error,
        )
        return None
