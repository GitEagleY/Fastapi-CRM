# FastAPI CRM


## Features

* **High Performance:** Fully asynchronous stack using FastAPI and SQLAlchemy 2.0.
* **Secure Auth:** JWT-based authentication with password hashing (Passlib/Bcrypt).
* **Sales Pipeline:** Manage Contacts, Deals, and Interaction history with relational integrity.
* **Advanced Querying:** Built-in support for complex filtering and pagination via reusable dependencies.
* **Structured Logging:** JSON-based logs for production observability.
* **Multi-Environment Docker:** Optimized multi-stage builds for local, staging, and production.
* **Robust Testing:** 90%+ coverage with Pytest and integration tests using dedicated Docker DBs.

---

## 🛠 Tech Stack

| Technology | Purpose |
| --- | --- |
| **FastAPI** | Modern web framework for high-performance APIs. |
| **uv** | Blazing fast Python package and environment manager. |
| **SQLAlchemy 2.0** | Asynchronous ORM with strict type hinting. |
| **Alembic** | Reliable database schema migrations. |
| **PostgreSQL** | Industry-standard relational database. |
| **GitHub Actions** | Automated CI/CD for linting, testing, and security checks. |

---

## 🚀 Quick Start (Local Development)

### 1. Prerequisites

* Ensure you have [uv](https://github.com/astral-sh/uv) installed.
* Install [Docker Desktop](https://www.docker.com/products/docker-desktop/).

### 2. Environment Setup

```bash
# Clone the repository
git clone
cd FastAPI-crm

# Initialize the environment and install dependencies
uv sync

# Configure environment variables
cp .env.example .env

```

### 3. Launching with Docker

FastAPI CRM uses a modular Docker Compose strategy. To start the local development environment with **hot-reload** enabled:

```bash
docker compose -f docker-compose.yml -f docker-compose.local.yml up --build

```

The API will be available at `http://localhost:8000`.

---

## 🏗 Project Structure

```text
FastAPI-crm/
├── app/
│   ├── api/            # Versioned API endpoints (v1)
│   ├── core/           # Config, Security, and Global Exception handlers
│   ├── db/             # Database session & engine management
│   ├── models/         # SQLAlchemy ORM definitions
│   ├── schemas/        # Pydantic V2 data validation models
│   └── services/       # Core business logic (Service Layer)
├── docker/             # Optimized Dockerfiles
├── migrations/         # Alembic database versions
├── tests/              # Pytest suite
├── docker-compose.yml  # Base configuration
└── docker-compose.local.yml # Local development overrides

```

---

## 🧪 Development Workflow

### Database Migrations

We use Alembic to manage database changes.

```bash
# Create a new migration
docker compose exec api alembic revision --autogenerate -m "description"

# Apply migrations
docker compose exec api alembic upgrade head

```

### Running Tests

Our CI pipeline runs these automatically, but you can run them locally:

```bash
# Run tests inside the docker environment
docker compose exec api pytest

```

### API Documentation

Once the app is running, explore the interactive documentation:

* **Swagger UI:** [http://localhost:8000/docs](https://www.google.com/search?q=http://localhost:8000/docs)
* **ReDoc:** [http://localhost:8000/redoc](https://www.google.com/search?q=http://localhost:8000/redoc)

---

## 🗺 Roadmap

* [x] Initial FastAPI + PostgreSQL Setup
* [x] Multi-stage Docker optimization
* [ ] JWT Authentication & User Management
* [ ] Redis caching for contact searches
* [ ] Role-Based Access Control (RBAC)
* [ ] Exportable Sales Reports (PDF/CSV)

