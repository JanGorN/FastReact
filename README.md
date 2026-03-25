# FastReact

Minimal example project demonstrating a FastAPI backend with a small React frontend.

Purpose

- Provide a compact, well-documented example for learning API design, testing, containerization and frontend integration.

Quick start

- Run services with Docker Compose:

  ```bash
  docker compose up --build
  # backend -> http://localhost:8484
  # frontend -> http://localhost:3434
  ```

Development

- Backend: [backend/app/main.py](backend/app/main.py) (FastAPI)
- Frontend: [frontend/src](frontend/src) (React + axios)

Infrastructure

- `infrastructure/api_gateway` contains a minimal OpenAPI spec and Terraform examples for deploying an AWS API Gateway in front of the backend.

Tests

- Backend tests: `backend/tests` (pytest + httpx async client)

Files of interest

- `docker-compose.yml` — runs backend and frontend containers
- `frontend/Dockerfile` and `frontend/nginx.conf` — build and serve the React app
- `backend/Dockerfile` — backend container image

License

- See the `LICENSE` file.
