## How to use the app

1. Install backend dependencies
   - Prefer `uv` (if installed): from repository root run:

     ```bash
     ./backend/install_with_uv.sh
     ```

   - Fallback using `pip` (requirements.txt is kept):

     ```bash
     python -m pip install --upgrade pip
     pip install --no-cache-dir -r backend/requirements.txt
     ```

2. Run backend locally

   ```bash
   # from repository root
   uvicorn app.main:app --reload --app-dir backend/app --host 0.0.0.0 --port 8484
   ```

   - API docs are available at: http://localhost:8484/docs

3. Run with Docker (compose)

   ```bash
   docker-compose up --build
   ```

4. Run tests (backend)

   ```bash
   # from repository root
   pytest backend/tests
   ```

5. Frontend (development)

   ```bash
   cd frontend
   npm install
   npm start
   ```

Files of interest

- [backend/uv.toml](backend/uv.toml)
- [backend/install_with_uv.sh](backend/install_with_uv.sh)
- [backend/Dockerfile](backend/Dockerfile)
- [docker-compose.yml](docker-compose.yml)
