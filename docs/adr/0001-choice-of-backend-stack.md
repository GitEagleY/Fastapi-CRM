### ADR 1: Choice of Backend Stack (FastAPI & uv)

**Status**
Accepted

**Context**
I require a modern, high-performance backend for the FastAPI CRM project. I need it to handle asynchronous database operations, provide clear API documentation, and maintain a strict developer workflow. I decided I needed a package manager faster than standard `pip` and a framework that minimizes boilerplate.

**Decision**
I have chosen **FastAPI** as the web framework and **uv** as the dependency manager.

**Rationale for FastAPI**

1. **Performance:** I am leveraging Starlette and Pydantic to ensure this is one of the fastest Python frameworks available.
2. **Developer Experience:** I want auto-generated OpenAPI docs to reduce friction.
3. **Type Safety:** I am using Python type hints for validation and editor support to reduce runtime bugs.
4. **Asynchronous:** I recognize that native `async/await` support is critical for I/O-bound CRM operations.

**Rationale for uv**

1. **Speed:** I am using `uv` because it is significantly faster than `pip`.
2. **Unified Tooling:** I am replacing `pip`, `pip-tools`, and `venv` with a single tool.
3. **Reproducibility:** I am using `uv.lock` to ensure deterministic builds across all environments.
4. **Docker Optimization:** I am using `uv` to create lean multi-stage Docker builds.

**Consequences**

* **Positive:** I expect faster CI/CD pipelines and better developer productivity.
* **Negative:** I acknowledge a learning curve for those unfamiliar with async patterns.
* **Neutral:** I will maintain `pyproject.toml` and `uv.lock` as the single sources of truth.
