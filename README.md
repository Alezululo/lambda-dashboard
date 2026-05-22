# Dashboard Analítico de Proyectos

Proyecto full-stack desarrollado como prueba técnica para construir un dashboard analítico de proyectos de construcción.

La solución permite gestionar proyectos, actividades, indicadores y reportes mediante una API REST en Django, y visualizar KPIs principales desde un frontend en React.

---

## Tecnologías utilizadas

### Backend

- Python
- Django
- Django REST Framework
- JWT con djangorestframework-simplejwt
- PostgreSQL
- Redis
- Gunicorn
- Docker

### Frontend

- JavaScript
- React
- Vite
- Axios
- Recharts
- CSS responsive

### Infraestructura

- Docker
- Docker Compose
- GitHub Actions
- Propuesta de arquitectura AWS

---

## Estructura del proyecto

```txt
lambda-dashboard/
├── backend/
│   ├── config/
│   ├── proyectos/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── manage.py
│
├── frontend/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
│
├── docs/
│   └── arquitectura_aws.md
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── docker-compose.yml
├── .env.example
└── README.md
```

---

## Variables de entorno

Crear un archivo `.env` en la raíz del proyecto tomando como base `.env.example`.

Ejemplo:

```env
POSTGRES_DB=lambda_dashboard
POSTGRES_USER=lambda_user
POSTGRES_PASSWORD=lambda_password
POSTGRES_HOST=db
POSTGRES_PORT=5432
DJANGO_SECRET_KEY=dev-secret-key
DJANGO_DEBUG=True
```

El archivo `.env` no se sube al repositorio.

---

## Ejecución con Docker

Desde la raíz del proyecto:

```bash
docker compose up --build
```

Esto levanta los servicios:

- `web`: backend Django con Gunicorn.
- `db`: PostgreSQL.
- `redis`: Redis.

El backend queda disponible en:

```txt
http://127.0.0.1:8000/api/
```
Para detener los contenedores:

```bash
docker compose down

---

## Crear superusuario

Con los contenedores corriendo:

```bash
docker compose exec web python manage.py createsuperuser
```

Panel de administración:

```txt
http://127.0.0.1:8000/admin/
```

---

## Cargar datos semilla

El proyecto incluye un fixture con datos de prueba para proyectos, actividades, indicadores y reportes.

Con Docker corriendo:

```bash
docker compose exec web python manage.py loaddata seed_dashboard.json
```

Esto permite probar rápidamente el dashboard sin crear datos manualmente.

---

## Ejecutar frontend

En otra terminal:

```bash
cd frontend
npm install
npm run dev
```

El frontend queda disponible en:

```txt
http://localhost:5173/
```

---

## Endpoints principales

### API Root

```txt
GET /api/
```

### Proyectos

```txt
GET    /api/proyectos/
POST   /api/proyectos/
GET    /api/proyectos/{id}/
PUT    /api/proyectos/{id}/
PATCH  /api/proyectos/{id}/
DELETE /api/proyectos/{id}/
```

### Actividades

```txt
/api/actividades/
```

### Indicadores

```txt
/api/indicadores/
```

### Reportes

```txt
/api/reportes/
```

### Resumen del dashboard

```txt
GET /api/dashboard/resumen/
```

Este endpoint retorna:

- Total de proyectos activos.
- Promedio de avance.
- Top 5 proyectos por rendimiento.
- Indicadores críticos debajo del umbral.

### Autenticación JWT

Obtener token:

```txt
POST /api/token/
```

Body:

```json
{
  "username": "usuario",
  "password": "contraseña"
}
```

Refrescar token:

```txt
POST /api/token/refresh/
```

---

## Funcionalidades backend

- Modelos Django para Proyecto, Actividad, Indicador y Reporte.
- API REST con Django REST Framework.
- CRUD completo mediante ViewSets.
- Autenticación JWT.
- Filtros, búsqueda, ordenamiento y paginación.
- Validaciones de negocio en serializers.
- Endpoint agregado `/api/dashboard/resumen/`.
- Admin de Django para gestión de datos.
- PostgreSQL como base de datos en Docker.
- Redis incluido para caché o tareas asíncronas futuras.

---

## Funcionalidades frontend

- Dashboard desarrollado con React.
- Custom hook `useProyectos` para consumo de API.
- Tarjetas KPI.
- Tabla de proyectos con:
  - Búsqueda.
  - Filtro por estado.
  - Ordenamiento.
  - Paginación.
- Gráfico de progreso con Recharts.
- Manejo de estados de carga, error y datos vacíos.
- Diseño responsive básico.

---

## Docker

El proyecto incluye:

- `backend/Dockerfile`
- `docker-compose.yml`
- `backend/.dockerignore`

Servicios configurados:

```txt
web   -> Django + Gunicorn
db    -> PostgreSQL
redis -> Redis
```

El backend ejecuta migraciones automáticamente al iniciar el contenedor.

---

## CI/CD

Se incluye un workflow básico de GitHub Actions en:

```txt
.github/workflows/ci.yml
```

El flujo realiza:

- Validación del backend con `python manage.py check`.
- Ejecución de migraciones.
- Build del frontend React.
- Build de la imagen Docker del backend.

No se configuró despliegue real a AWS porque no se usaron credenciales ni recursos reales de AWS.

---

## Arquitectura AWS propuesta

La arquitectura propuesta se encuentra documentada en:

```txt
docs/arquitectura_aws.md
```

Resumen:

- Frontend React: S3 + CloudFront.
- Backend Django: ECS Fargate con Docker.
- Base de datos: RDS PostgreSQL Multi-AZ.
- Redis: ElastiCache Redis.
- Seguridad: VPC, subredes públicas/privadas y Security Groups.
- Logs: CloudWatch.

Esta arquitectura es una propuesta teórica de despliegue y no fue desplegada realmente en AWS.

---

## Decisiones técnicas

- Se usó Django REST Framework para construir una API REST mantenible.
- Se usaron ViewSets para implementar CRUD de forma clara y consistente.
- Se implementó JWT para autenticación.
- Se usó PostgreSQL en Docker para acercar el entorno local a un entorno productivo.
- Se incluyó Redis como base para futuras mejoras de caché o procesamiento asíncrono.
- En frontend se separó la carga de datos en un custom hook y la presentación en componentes reutilizables.
- La lógica de filtros, ordenamiento y paginación se implementó en la tabla porque corresponde al estado local de presentación.

---

## Mejoras futuras

- Agregar pruebas unitarias con pytest y React Testing Library.
- Agregar documentación Swagger/OpenAPI.
- Implementar permisos por roles.
- Usar Celery + Redis para generación de reportes pesados.
- Implementar caché real para consultas frecuentes.
- Desplegar en AWS usando ECS, RDS, S3 y CloudFront.
- Agregar TypeScript en el frontend.