# Stage 1: The Builder (Construction Site)
FROM python:3.12-slim-bookworm AS builder
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

WORKDIR /app

# Enable bytecode compilation for faster startup
ENV UV_COMPILE_BYTECODE=1
# Copy only dependency files first to leverage Docker caching
COPY pyproject.toml uv.lock ./

# Install dependencies into /app/.venv
# --frozen ensures we use the exact versions from uv.lock
RUN uv sync --frozen --no-install-project --no-dev

# Stage 2: Development (Hot-Reloading)
FROM python:3.12-slim-bookworm AS development
WORKDIR /app
# Copy the virtual environment we built
COPY --from=builder /app/.venv /app/.venv
# Copy the actual code
COPY . .
# Put the venv at the front of the PATH
ENV PATH="/app/.venv/bin:$PATH"
# No CMD here - we define it in docker-compose.local.yml

# Stage 3: Production (Lean & Fast)
FROM python:3.12-slim-bookworm AS production
WORKDIR /app
COPY --from=builder /app/.venv /app/.venv
COPY . .
ENV PATH="/app/.venv/bin:$PATH"

# Production-ready execution
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]