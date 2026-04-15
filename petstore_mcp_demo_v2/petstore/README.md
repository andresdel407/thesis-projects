# 🐾 PetStore MCP Demo

Demo completa: Django API + MCP Server + Claude Desktop genera tests con pytest.

---

## 📁 Estructura del proyecto

```
petstore/
├── Dockerfile                  ← Django API
├── docker-compose.yml          ← 3 servicios: web, mcp, test
├── manage.py
├── pytest.ini
├── requirements.txt
├── claude_desktop_config.json  ← config para Claude Desktop ⭐
│
├── petstore/                   ← configuración Django
│   ├── settings.py
│   └── urls.py
│
├── pets/                       ← app principal (CRUD)
│   ├── models.py               (Category, Pet)
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── mcp_server/                 ← MCP Server ⭐
│   ├── server.py               (3 tools: list, read, generate)
│   ├── requirements.txt
│   └── Dockerfile
│
└── tests/
    ├── conftest.py
    ├── test_models.py
    └── test_endpoints.py
```

---

## 🚀 Paso 1 — Levantar la API Django

```bash
cd petstore/
docker compose up web
```

Verifica que funciona:
```
GET http://localhost:8000/api/pets/
GET http://localhost:8000/api/categories/
```

---

## 🔌 Paso 2 — Conectar el MCP Server a Claude Desktop

### Ubicación del archivo de config según tu OS:

| OS      | Ruta                                                        |
|---------|-------------------------------------------------------------|
| macOS   | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Windows | `%APPDATA%\Claude\claude_desktop_config.json`               |
| Linux   | `~/.config/Claude/claude_desktop_config.json`               |

### Contenido a pegar (ajusta la ruta absoluta):

```json
{
  "mcpServers": {
    "petstore": {
      "command": "docker",
      "args": [
        "compose",
        "-f",
        "/RUTA/ABSOLUTA/petstore/docker-compose.yml",
        "run",
        "--rm",
        "-i",
        "mcp"
      ]
    }
  }
}
```

> ⚠️ Reemplaza `/RUTA/ABSOLUTA/petstore/` con la ruta real donde clonaste el proyecto.
> Ejemplo macOS: `/Users/tuusuario/projects/petstore/docker-compose.yml`

### Reinicia Claude Desktop

Cierra y vuelve a abrir Claude Desktop. Deberías ver el ícono 🔌 con `petstore` conectado.

---

## 🎬 Paso 3 — Demo en Claude Desktop

Una vez conectado, escribe esto en Claude Desktop:

```
Tengo un proyecto Django llamado PetStore. 
Usa las tools disponibles para:
1. Listar los archivos del proyecto
2. Leer models.py, views.py y serializers.py
3. Generar tests completos con pytest para modelos y endpoints
4. Guardar los tests en tests/test_generated.py
```

Claude va a:
1. Llamar `list_project_files` → ver qué hay
2. Llamar `read_project_file` × 3 → leer el código
3. Generar los tests internamente
4. Llamar `generate_tests` → guardar el archivo

---

## ✅ Paso 4 — Correr los tests generados

```bash
docker compose run test
```

O solo los tests generados:
```bash
docker compose run test tests/test_generated.py -v
```

---

## 🛠️ Tools del MCP Server

| Tool                | Qué hace                                      |
|---------------------|-----------------------------------------------|
| `list_project_files`| Lista los archivos disponibles del proyecto   |
| `read_project_file` | Lee el contenido de un archivo específico     |
| `generate_tests`    | Guarda el código de tests generado por Claude |

---

## 🐛 Troubleshooting

**Claude Desktop no muestra el MCP:**
- Verifica que la ruta en el JSON es absoluta y correcta
- Asegúrate que Docker está corriendo
- Revisa logs: `docker compose logs mcp`

**Error al guardar tests:**
- Verifica que el volumen en docker-compose apunta a la carpeta correcta

**Tests fallan:**
- Corre primero `docker compose up web` para que la DB esté migrada
