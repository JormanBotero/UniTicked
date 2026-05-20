# UniTicket

Sistema web para el reporte y gestión de fallas técnicas en laboratorios universitarios, desarrollado con Django y desplegado mediante un ecosistema DevOps con Jenkins y Docker.

---

# Requisitos previos
Antes de ejecutar el proyecto es necesario tener instalado:

- Python 3.x
- Git
- Docker

### Instalación de Docker
- En Windows se recomienda instalar Docker Desktop
- En Linux se puede instalar Docker Engine y Docker Compose Plugin.

Verificar instalación:

```bash
docker --version
docker compose version
```

---

## Configuración inicial (una sola vez)

### 1. Clonar el repositorio
```bash
git clone https://github.com/TU-USUARIO/UniTicked.git
cd UniTicked
```

### 2. Cambiar a la rama de desarrollo
```bash
git checkout develop
```

### 3. Crear y activar el entorno virtual
```bash
# Crear
python -m venv venv

# Activar en Windows
venv\Scripts\activate

# Activar en macOS/Linux
source venv/bin/activate
```

### 4. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 5. Configurar variables de entorno

El `.env` debe contener:

```env
POSTGRES_DB=
POSTGRES_USER=
POSTGRES_PASSWORD=
DATABASE_URL=
DJANGO_SECRET_KEY=
DJANGO_DEBUG=
DJANGO_ALLOWED_HOSTS=
SECRET_KEY=
```

---

# Ejecución del proyecto con Docker

Una vez configurado el `.env`, ejecutar:

```bash
docker compose up --build
```

Este comando:

- Construye la imagen Docker del proyecto.
- Levanta los contenedores definidos en `docker-compose.yml`.
- Inicia la aplicación Django y la base de datos PostgreSQL.

Cuando la ejecución termine correctamente, la aplicación estará disponible en:

```txt
http://localhost:7006
```

Para detener los contenedores:

```bash
CTRL + C
```

O en segundo plano:

```bash
docker compose down
```

---

## Flujo de trabajo con Git (Gitflow)

**Nunca trabajar directo en `develop` o `main`.**

```bash
# 1. Crear rama para tu tarea
git checkout -b feature/nombre-de-la-tarea

# 2. Hacer cambios y commits
git add .
git commit -m "feat: descripción de lo que hiciste"

# 3. Subir la rama
git push origin feature/nombre-de-la-tarea

# 4. Abrir Pull Request hacia develop en GitHub
# 5. Esperar revisión de un compañero
# 6. Jenkins valida automáticamente el código
```

### Convención de mensajes de commit
| Prefijo | Uso |
|---------|-----|
| `feat:` | Nueva funcionalidad |
| `fix:` | Corrección de bug |
| `ci:` | Cambios en pipeline o infraestructura |
| `chore:` | Tareas de mantenimiento |
| `docs:` | Documentación |

---

## Infraestructura

| Componente | Valor |
|------------|-------|
| VPS | http://45.55.145.98 |
| Jenkins | http://45.55.145.98:8086 |
| App en producción | http://45.55.145.98:7006 |
| Webhook | http://45.55.145.98:9006/github-webhook/ |
| Base de datos | PostgreSQL 15 |
| Identificador Docker | uniticket-grupo-6 |

---

## Estructura del proyecto

```
UniTicked-UV/
├── accounts/           → App de usuarios y roles
├── tickets/            → App principal de incidencias
├── templates/          → HTML de todas las páginas
├── static/             → Archivos estáticos
├── uniticket/          → Configuración Django
├── Dockerfile          → Imagen de la aplicación
├── docker-compose.yml  → Orquestación de contenedores
├── Jenkinsfile         → Pipeline CI/CD
├── requirements.txt    → Dependencias del proyecto
├── manage.py
└── .env                → Variables de entorno (NO subir a GitHub)
```

---

## Notas importantes
- Antes de subir cualquier archivo verificar que los siguientes comandos no arrojen errores:
```bash
flake8 . --exclude=venv,__pycache__,migrations,staticfiles --format=default
```
```bash
bandit -r . -ll --exclude ./venv,./migrations -f txt
```

- El archivo `.env` **nunca** se sube a GitHub.
- Siempre trabajar en ramas `feature/` — nunca directo en `develop`.
- Todo PR debe ser revisado por al menos un compañero antes de mergear.

---

> Este README se actualizará a medida que se implemente el código.