# LearnHub

Plataforma de cursos online con arquitectura de microservicios y arquitectura hexagonal.

## Tech Stack

- **Backend**: FastAPI (Python)
- **Frontend**: React + Vite + TypeScript
- **Base de datos**: PostgreSQL
- **Cache**: Redis
- **Gateway**: Nginx
- **IA**: OpenAI API
- **Pagos**: Stripe

## Arquitectura

```
┌─────────────────────────────────────────┐
│              API Gateway                │
├─────────┬─────────┬─────────┬───────────┤
│  Auth   │ Courses │ Payments│    AI     │
│ Service │ Service │ Service │  Service  │
└─────────┴─────────┴─────────┴───────────┘
```

## Servicios

| Servicio | Puerto | Descripción |
|----------|--------|-------------|
| Auth | 8001 | Autenticación JWT |
| Courses | 8002 | Gestión de cursos |
| Payments | 8003 | Pagos con Stripe |
| AI | 8004 | Tutor inteligente |

## Primeros pasos

```bash
# Copiar variables de entorno
cp .env.example .env

# Iniciar servicios
make up

# Ver logs
make logs

# Detener servicios
make down
```

## Commits

- `v0.1-base`: Infraestructura base (Docker, Nginx)
- `v0.2-auth-skeleton`: Estructura auth-service