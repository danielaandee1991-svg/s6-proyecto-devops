# S6 – Proyecto DevOps: catálogo de documentos (Nginx + Flask + Docker Compose)

Solución web local para una unidad administrativa que hoy comparte documentos por carpetas y correo, con versiones distintas y sin forma uniforme de comprobar que el servicio funciona. Incluye una interfaz (frontend) y una API que entrega un **catálogo simulado de documentos** (datos ficticios), todo versionado en GitHub y con un pipeline de GitHub Actions.

## Arquitectura
```
Navegador → frontend (Nginx:alpine, 8080→80) → api (Python Flask, puerto interno 5000)
```
- Red propia `app-net`; el frontend llama a la API por el nombre de servicio `api` (no `localhost`).
- La API **no** se publica en el equipo anfitrión.
- Endpoints: `GET /health` y `GET /api/documentos` (filtro opcional `?categoria=`).

## Estructura
```
s6-proyecto-devops/
├── frontend/ (Dockerfile, src/)
├── api/ (Dockerfile, src/, tests/, requirements*.txt)
├── config/nginx.conf
├── .github/workflows/ci-pipeline.yml
├── compose.yaml
├── .env.example
├── .gitignore
├── README.md
└── evidencias/
```

## Requisitos
Git, Docker Desktop con Docker Compose, navegador web y una terminal (PowerShell, CMD o Git Bash).

## Instalación y configuración
```bash
git clone https://github.com/<TU_USUARIO>/s6-proyecto-devops.git
cd s6-proyecto-devops
cp .env.example .env        # Windows: copy .env.example .env
```

## Ejecución
```bash
docker compose config           # valida la configuración
docker compose up -d --build    # construye e inicia ambos servicios
```
Abrir http://localhost:8080

## Pruebas y verificación
```bash
docker compose ps                                  # estado y healthchecks (healthy)
curl http://localhost:8080/health                  # {"status":"ok",...}
curl http://localhost:8080/api/documentos          # catálogo en JSON
docker compose logs api frontend                   # logs de ambos servicios
curl -m 3 http://localhost:5000/health             # debe FALLAR: la API no está expuesta
```
Pruebas unitarias de la API (opcional, requiere Python):
```bash
pip install -r api/requirements-dev.txt
pytest api/tests -v
```

## Detención ordenada
```bash
docker compose down
```

## Pipeline (GitHub Actions)
Se ejecuta en `push` y `pull_request` hacia `main`: validación de `compose.yaml`, build, pruebas (unitarias + `/health` + `/api/documentos`) y **deploy simulado** (solo muestra el procedimiento; no publica en servidores externos).

## Seguridad: cómo se evita publicar información sensible
- Solo se versiona `.env.example` con valores **ficticios**; el `.env` real está en `.gitignore`.
- No hay credenciales, tokens ni datos personales en el repositorio; los datos del catálogo son simulados.
- La API corre con usuario sin privilegios y no se expone al anfitrión.
- Antes de cada commit: `git status` y `git diff --staged`; verificar con `git ls-files` que `.env` no aparece.

## Flujo de trabajo
Ramas `feature/*` → commits pequeños → Pull Request hacia `main` → pipeline en verde → merge.

## Evidencias
Las capturas de pantalla de la ejecución y verificación se guardan en la carpeta `evidencias/`.

