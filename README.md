# Security API - Backend

API REST con autenticación mediante API Key (anti-patrón de seguridad para fines educativos).

## Endpoints

| Método | Endpoint | API Key | Descripción |
|--------|----------|---------|-------------|
| GET | `/health` | ❌ | Estado del servidor |
| GET | `/api/data` | ✅ | Datos protegidos |
| POST | `/api/data` | ✅ | Envío de datos |

## Instalación

### Opción 1: Docker (Recomendado)

```bash
# Clonar repositorio
git clone https://github.com/CalebAltaZa/security-api.git
cd security-api

# Ejecutar con Docker Compose
docker compose up -d
```

La aplicación estará disponible en `http://localhost:8080`

### Opción 2: Instalación Manual

```bash
# Clonar repositorio
git clone https://github.com/CalebAltaZa/security-api.git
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

### Con Docker

```bash
docker compose up -d
```

### Sin Docker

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
curl http://localhost:8080/health

# GET sin API key (401)
curl http://localhost:8080/api/data

# GET con API key correcta (200)
curl -H "x-api-key: mi-api-key-secreta-123" http://localhost:8080/api/data

# POST con API key correcta (200)
curl -X POST -H "x-api-key: mi-api-key-secreta-123" http://localhost:8080/api/data
```

## Nota de Seguridad

Este proyecto implementa un **anti-patrón de autenticación** con fines educativos. En producción, se deben usar mecanismos como OAuth 2.0, JWT o autenticación basada en sesiones.
