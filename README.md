# Security API - Backend

API REST con autenticación mediante API Key (anti-patrón de seguridad para fines educativos).

## Endpoints

| Método | Endpoint | API Key | Descripción |
|--------|----------|---------|-------------|
| GET | `/health` | ❌ | Estado del servidor |
| GET | `/api/data` | ✅ | Datos protegidos |
| POST | `/api/data` | ✅ | Envío de datos |

## Instalación

```bash
# Clonar repositorio
git clone https://github.com/USUARIO/security-api.git
cd security-api

# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# Instalar dependencias
pip install -r requirements.txt

# Configurar API Key (opcional)
cp .env.example .env
# Editar .env con tu API key personalizada
```

## Ejecución

```bash
python app.py
```

El servidor estará disponible en `http://localhost:5000`

## Tests

```bash
pytest tests/ -v
```

## Ejemplos con cURL

```bash
# Health check
curl http://localhost:5000/health

# GET sin API key (401)
curl http://localhost:5000/api/data

# GET con API key correcta (200)
curl -H "x-api-key: mi-api-key-secreta-123" http://localhost:5000/api/data

# POST con API key correcta (200)
curl -X POST -H "x-api-key: mi-api-key-secreta-123" http://localhost:5000/api/data
```

## Nota de Seguridad

Este proyecto implementa un **anti-patrón de autenticación** con fines educativos. En producción, se deben usar mecanismos como OAuth 2.0, JWT o autenticación basada en sesiones.
