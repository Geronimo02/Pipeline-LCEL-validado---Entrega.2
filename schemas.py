"""Define el esquema de salida validado con Pydantic (como Zod en JS/TS).

Parte del flujo: texto → prompt → modelo → AnalisisTecnico.
"""

from typing import Literal  # Restringe un campo a opciones fijas (enum simple)
from pydantic import BaseModel, Field  # BaseModel valida tipos; Field agrega reglas


class AnalisisTecnico(BaseModel):
    """Formulario estructurado con las entidades técnicas extraídas de un texto."""

    # Lista de tecnologías; min_length=1 impide que venga una lista vacía []
    tecnologias: list[str] = Field(
        ...,
        min_length=1,
        description="Lista de tecnologías, herramientas o servicios mencionados en el texto.",
    )

    # Solo acepta uno de estos tres valores exactos
    nivel_de_criticidad: Literal["baja", "media", "alta"] = Field(
        ...,
        description="Urgencia técnica del incidente o arquitectura descripta.",
    )

    # Resumen breve; min_length=1 evita respuestas vacías
    resumen_tecnico: str = Field(
        ...,
        min_length=1,
        description="Resumen claro del problema o arquitectura en una o dos oraciones.",
    )
