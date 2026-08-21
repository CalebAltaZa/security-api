# Best Practices Guide

## Architecture Overview

```
                    Browser
                       |
                       v
                 +-----------+
                 |   Nginx   |  :80
                 +-----------+
                    /    \
                   /      \
        Static Files    /api/*
              |              |
              v              v
        Frontend        +-----------+
                        |  Backend  |  :5000
                        +-----------+
```

## Docker Best Practices

### 1. Use Specific Image Versions

```dockerfile
# Bad
FROM python:latest

# Good
FROM python:3.14-slim
```

### 2. Multi-stage Builds (for production)

```dockerfile
FROM python:3.14-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

FROM python:3.14-slim
WORKDIR /app
COPY --from=builder /usr/local/lib/python3.14/site-packages /usr/local/lib/python3.14/site-packages
COPY . .
CMD ["python", "app.py"]
```

### 3. Use .dockerignore

```
__pycache__
*.pyc
.env
.git
.gitignore
tests/
.pytest_cache/
venv/
```

### 4. Non-root User

```dockerfile
FROM python:3.14-slim
RUN useradd -m appuser
WORKDIR /app
COPY . .
RUN chown -R appuser:appuser /app
USER appuser
CMD ["python", "app.py"]
```

## Nginx Best Practices

### 1. Reverse Proxy Configuration

```nginx
upstream flask_app {
    server backend:5000;
}

server {
    listen 80;
    
    location /api/ {
        proxy_pass http://flask_app;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

### 2. Security Headers

```nginx
add_header X-Frame-Options "SAMEORIGIN" always;
add_header X-Content-Type-Options "nosniff" always;
add_header X-XSS-Protection "1; mode=block" always;
add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
```

### 3. Gzip Compression

```nginx
gzip on;
gzip_types text/plain text/css application/json application/javascript;
gzip_min_length 256;
```

### 4. Rate Limiting

```nginx
limit_req_zone $binary_remote_addr zone=api:10m rate=10r/s;

location /api/ {
    limit_req zone=api burst=20 nodelay;
    proxy_pass http://flask_app;
}
```

## Security Best Practices

### 1. Environment Variables

```bash
# .env (never commit this)
API_KEY=your-secret-key-here
FLASK_ENV=production
```

### 2. Input Validation

```python
from flask import request, abort

@app.route("/api/data", methods=["POST"])
@require_api_key
def post_data():
    if not request.is_json:
        abort(400)
    data = request.get_json()
    # Validate data structure
```

### 3. Error Handling

```python
@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500
```

### 4. Logging

```python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.route("/api/data")
@require_api_key
def get_data():
    logger.info("GET /api/data accessed")
    return jsonify({...})
```

## Docker Compose Best Practices

### 1. Use Networks

```yaml
networks:
  app-network:
    driver: bridge
```

### 2. Use Volumes for Persistence

```yaml
volumes:
  - ./data:/app/data
```

### 3. Health Checks

```yaml
services:
  backend:
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:5000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
```

### 4. Resource Limits

```yaml
services:
  backend:
    deploy:
      resources:
        limits:
          cpus: '0.5'
          memory: 512M
```

## Production Checklist

- [ ] Use HTTPS (Let's Encrypt + Certbot)
- [ ] Set `FLASK_ENV=production`
- [ ] Disable debug mode
- [ ] Use environment variables for secrets
- [ ] Implement rate limiting
- [ ] Add logging
- [ ] Set up monitoring
- [ ] Configure backups
- [ ] Use Docker secrets for sensitive data
- [ ] Implement health checks

## Common Anti-Patterns to Avoid

1. **Hardcoding secrets** in source code
2. **Using `latest` tag** in Docker images
3. **Running as root** in containers
4. **Exposing unnecessary ports**
5. **Skipping health checks**
6. **Not using `.dockerignore`**
7. **Storing secrets in environment variables** (use Docker secrets instead)
