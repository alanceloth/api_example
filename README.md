# Educational FastAPI Project

This is a simple FastAPI project designed to teach the basics of APIs. It includes six endpoints that demonstrate CRUD operations.

## Setup

1. Create a virtual environment (recommended):
```bash
python3 -m venv .venv
```

2. Activate the virtual environment:
```bash
source .venv/bin/activate
```

3. Install dependencies inside the venv:
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

4. Run the application:
```bash
uvicorn main:app --reload
```

5. Open your browser to: http://127.0.0.1:8000/docs

To deactivate the virtual environment later:
```bash
deactivate
```

## Docker

Build and run locally (no need for a local venv when using Docker):

```bash
# Build image
docker build -t educational-fastapi .

# Run container (maps 8000 -> 8000)
docker run --rm -p 8000:8000 educational-fastapi
```

Notes:
- The container uses an internal venv and honors the `PORT` env var. Locally, it defaults to 8000.
- To use a custom port locally: `docker run --rm -e PORT=9000 -p 9000:9000 educational-fastapi`.

## Endpoints

1. `GET /` - Welcome message with available endpoints
2. `GET /tasks` - Get all tasks
3. `POST /tasks` - Create a new task
4. `PUT /tasks/{task_id}` - Replace a task by ID
5. `PATCH /tasks/{task_id}` - Partially update a task by ID
6. `DELETE /tasks/{task_id}` - Delete a task by ID

## What is an API?

An API (Application Programming Interface) is a set of rules that allows different software applications to communicate with each other. This project demonstrates a simple REST API that performs basic CRUD (Create, Read, Update, Delete) operations on a list of tasks.

### Key Concepts:
- **Endpoint**: A specific URL that represents an object/collection (e.g., `/tasks`)
- **HTTP Methods**: 
  - `GET`: Retrieve data
  - `POST`: Create new data
  - `PUT/PATCH`: Update existing data
  - `DELETE`: Remove data
- **Status Codes**: 
  - 200: Success
  - 201: Created
  - 404: Not Found
  - 500: Server Error

## Deploy to Railway (via GitHub)

1. Push this project to GitHub:
   ```bash
   git init
   git add .
   git commit -m "feat: educational fastapi with docker"
   git branch -M main
   git remote add origin https://github.com/<seu-usuario>/<seu-repo>.git
   git push -u origin main
   ```
2. No Railway:
   - New Project → Deploy from GitHub Repo → selecione seu repositório.
   - Railway detectará o `Dockerfile` automaticamente e construirá a imagem.
   - Não é necessário definir Start Command (usa o `CMD` do Dockerfile: `./start.sh`).
   - A variável `PORT` é injetada automaticamente pelo Railway.
3. Após o deploy, abra a URL gerada e acesse `/docs` para testar.

Opcional (CLI):
- Instale o CLI (`brew install railwayapp/railway/railway` ou `npm i -g @railway/cli`).
- Faça login (`railway login`) e vincule o projeto (`railway init`).
- Deploy: `railway up`.
