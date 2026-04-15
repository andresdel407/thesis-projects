"""
PetStore MCP Server
-------------------
Expone 3 tools para que Claude Desktop pueda:
  1. Listar archivos del proyecto Django
  2. Leer el contenido de cualquier archivo
  3. Generar tests con pytest y guardarlos
"""

import os
import json
from pathlib import Path
from mcp.server.fastmcp import FastMCP

# ── Configuración ─────────────────────────────────────────────────────────────

# Ruta al proyecto Django (ajustar si es necesario)
PROJECT_ROOT = Path(os.environ.get("PROJECT_ROOT", "/project"))

# Archivos relevantes para generar tests
RELEVANT_FILES = [
    "pets/models.py",
    "pets/serializers.py",
    "pets/views.py",
    "pets/urls.py",
    "petstore/settings.py",
]

mcp = FastMCP("petstore-mcp")


# ── Tool 1: Listar archivos del proyecto ──────────────────────────────────────

@mcp.tool()
def list_project_files() -> str:
    """
    Lista todos los archivos relevantes del proyecto Django PetStore.
    Retorna la estructura de archivos disponibles para inspección.
    """
    result = []
    result.append("📁 Archivos del proyecto PetStore:\n")

    for rel_path in RELEVANT_FILES:
        full_path = PROJECT_ROOT / rel_path
        if full_path.exists():
            size = full_path.stat().st_size
            result.append(f"  ✅ {rel_path}  ({size} bytes)")
        else:
            result.append(f"  ❌ {rel_path}  (no encontrado)")

    result.append(f"\n📂 PROJECT_ROOT: {PROJECT_ROOT}")
    return "\n".join(result)


# ── Tool 2: Leer contenido de un archivo ──────────────────────────────────────

@mcp.tool()
def read_project_file(file_path: str) -> str:
    """
    Lee el contenido de un archivo del proyecto Django.
    
    Args:
        file_path: Ruta relativa al archivo, ej: 'pets/models.py'
    
    Returns:
        Contenido del archivo como string.
    """
    # Seguridad: solo permitir archivos dentro del proyecto
    full_path = (PROJECT_ROOT / file_path).resolve()
    if not str(full_path).startswith(str(PROJECT_ROOT.resolve())):
        return "❌ Error: acceso denegado fuera del proyecto."

    if not full_path.exists():
        available = "\n".join(f"  - {f}" for f in RELEVANT_FILES)
        return f"❌ Archivo '{file_path}' no encontrado.\n\nArchivos disponibles:\n{available}"

    try:
        content = full_path.read_text(encoding="utf-8")
        return f"# 📄 {file_path}\n\n```python\n{content}\n```"
    except Exception as e:
        return f"❌ Error leyendo {file_path}: {e}"


# ── Tool 3: Generar y guardar tests ───────────────────────────────────────────

@mcp.tool()
def generate_tests(test_content: str, target_file: str = "tests/test_generated.py") -> str:
    """
    Guarda el código de tests generado por Claude en el proyecto.
    
    Args:
        test_content: Código Python con los tests pytest a guardar.
        target_file:  Ruta relativa donde guardar los tests
                      (default: tests/test_generated.py)
    
    Returns:
        Confirmación de éxito o mensaje de error.
    """
    full_path = (PROJECT_ROOT / target_file).resolve()

    # Seguridad: solo permitir escritura dentro del proyecto
    if not str(full_path).startswith(str(PROJECT_ROOT.resolve())):
        return "❌ Error: no se puede escribir fuera del proyecto."

    # Asegurar que el directorio existe
    full_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        full_path.write_text(test_content, encoding="utf-8")
        lines = len(test_content.splitlines())
        return (
            f"✅ Tests guardados exitosamente en: {target_file}\n"
            f"   📝 {lines} líneas escritas\n"
            f"   📂 Ruta completa: {full_path}\n\n"
            f"Para correr los tests:\n"
            f"  docker-compose run test"
        )
    except Exception as e:
        return f"❌ Error guardando tests: {e}"


# ── Entrypoint ────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    mcp.run(transport="stdio")
