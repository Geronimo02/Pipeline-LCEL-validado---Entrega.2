"""Script de ejemplo para ejecutar el pipeline de análisis técnico de forma asíncrona."""

import asyncio  # Permite ejecutar funciones async desde la terminal
import logging  # Muestra los logs de validación y posibles reintentos

from chain import process_text

# Configuramos el formato de logs para ver el flujo en consola
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)

TEXTO_EJEMPLO = (
    "ERROR 503 en /api/pedidos: la API en FastAPI no responde en horario pico. "
    "Redis devuelve timeouts y PostgreSQL llegó al máximo de conexiones."
)


async def main() -> None:
    """Ejecuta el análisis sobre un log de ejemplo e imprime el JSON validado."""
    resultado = await process_text(TEXTO_EJEMPLO)

    if resultado is None:
        print("No se pudo obtener un análisis válido.")
        return

    # model_dump_json() convierte el objeto Pydantic en texto JSON formateado
    print(resultado.model_dump_json(indent=2))


if __name__ == "__main__":
    asyncio.run(main())
