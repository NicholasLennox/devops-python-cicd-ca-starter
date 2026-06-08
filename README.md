# Movies API

**Noroff Vocational College - DevOps: CI/CD | Course Assessment Starter**

## Brief

Pricefixers has been engaged by a streaming startup to build a movies catalogue API. Partner platforms will use the API to pull movie data into their own applications. This repository is the starting point for the proof of concept.

The application is a Flask API backed by an in-memory data store. It is containerised with Docker and designed to be deployed through an Azure DevOps pipeline to Azure App Service.

The application has some incomplete features to be completed as part of the course assessment.

## Project structure

```
movies-api/
├── pyproject.toml
├── Dockerfile
├── .env.example
├── .gitignore
├── app/
│   ├── __init__.py
│   └── movies.py
└── tests/
    ├── conftest.py
    ├── test_health.py
    └── test_movies.py
```

## Running locally

Clone the repository and set up a virtual environment:

```bash
python -m venv venv
source venv/Scripts/activate   # Windows (Git Bash)
source venv/bin/activate       # Mac / Linux

pip install -e ".[dev]"
```

Copy the example environment file and set your values:

```bash
cp .env.example .env
```

Run the test suite:

```bash
pytest
```

Run the application:

```bash
flask --app app run
```

The API will be available at `http://localhost:5000`.

**Run with Docker:**

```bash
docker build -t movies-api .
docker run -p 8000:8000 --env-file .env movies-api
```

The API will be available at `http://localhost:8000`

## Endpoints

| Method | Path | Description |
|---|---|---|
| GET | /health | Returns the application status and environment |
| GET | /movies | Returns the full movie catalogue |
| GET | /movies/{id} | Returns a single movie by its id |

## Deployment

The application is deployed via Azure DevOps pipelines to Azure App Service. The container is built and pushed to Azure Container Registry as part of the pipeline. Environment configuration is supplied through App Service application settings at runtime.