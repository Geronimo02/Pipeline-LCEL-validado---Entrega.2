"""Tests unitarios de la cadena LCEL usando modelos falsos (sin gastar tokens)."""

import pytest
from langchain_core.runnables import RunnableLambda
from pydantic import ValidationError

from chain import crear_cadena, extractor_falso, process_text
from schemas import AnalisisTecnico


def test_esquema_rechaza_datos_invalidos():
    """Verifica que Pydantic rechace listas vacías y criticidades fuera de baja/media/alta."""
    with pytest.raises(ValidationError):
        AnalisisTecnico(
            tecnologias=[],
            nivel_de_criticidad="alta",
            resumen_tecnico="Falta al menos una tecnología.",
        )

    with pytest.raises(ValidationError):
        AnalisisTecnico(
            tecnologias=["Redis"],
            nivel_de_criticidad="urgente",
            resumen_tecnico="Criticidad no permitida.",
        )


async def test_devuelve_un_analisis_valido():
    """Caso 1: con el modelo falso, devuelve un AnalisisTecnico con al menos una tecnología."""
    cadena = crear_cadena(RunnableLambda(extractor_falso))
    resultado = await process_text("Redis no responde en producción", cadena=cadena)

    assert isinstance(resultado, AnalisisTecnico)
    assert len(resultado.tecnologias) >= 1
    assert resultado.nivel_de_criticidad in ("baja", "media", "alta")


async def test_reintenta_si_el_formulario_viene_mal():
    """Caso 2: si falla la primera vez por ValidationError y acierta la segunda, se recupera."""
    intentos = 0

    def extractor_inestable(_mensajes):
        nonlocal intentos
        intentos += 1
        if intentos == 1:
            # Dispara ValidationError en el primer intento para probar .with_retry()
            return AnalisisTecnico(
                tecnologias=[],
                nivel_de_criticidad="alta",
                resumen_tecnico="Intento inválido.",
            )
        return AnalisisTecnico(
            tecnologias=["FastAPI", "PostgreSQL"],
            nivel_de_criticidad="media",
            resumen_tecnico="Recuperado en el segundo intento.",
        )

    cadena = crear_cadena(RunnableLambda(extractor_inestable))
    resultado = await process_text("Timeout en FastAPI con PostgreSQL", cadena=cadena)

    assert intentos == 2
    assert isinstance(resultado, AnalisisTecnico)
    assert resultado.tecnologias == ["FastAPI", "PostgreSQL"]


async def test_si_siempre_falla_devuelve_none():
    """Caso 3: si falla todos los reintentos, process_text devuelve None sin lanzar excepción."""
    intentos = 0

    def extractor_roto(_mensajes):
        nonlocal intentos
        intentos += 1
        # Siempre devuelve un dato inválido (dispara ValidationError en cada intento)
        return AnalisisTecnico(
            tecnologias=[],
            nivel_de_criticidad="alta",
            resumen_tecnico="Siempre falla.",
        )

    cadena = crear_cadena(RunnableLambda(extractor_roto))
    resultado = await process_text("Texto cualquiera", cadena=cadena)

    assert intentos == 3
    assert resultado is None
