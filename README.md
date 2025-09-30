# ipython-mariadb — Jupyter + Python MariaDB integration (Hackathon submission)

**Track:** Integration — Make MariaDB Easy to Access and Use (Python)

**Short idea (one-liner):**
Provide a lightweight IPython/Jupyter `%mariadb` magic, developer utilities, and example integrations (FastAPI, LangChain-compatible retriever example, Docker + Kubernetes manifests) so MariaDB becomes trivial to use in notebooks, microservices, and AI pipelines.

## Problem statement
Although MariaDB provides a stable Python connector, there is inconsistent first-class integration inside Python data-science and web stacks. Existing notebook magics (`ipython-sql`, `jupysql`) either target SQLAlchemy or lack modern features like native connector usage, pandas-first integration, simple connection management, plot helpers, and small example stacks for deployment.

## Our approach
1. Build a simple, dependency-light Jupyter/IPython magic `%%mariadb` and `%mariadb` that:
   - Uses the official `mariadb` Connector/Python when available.
   - Returns `pandas.DataFrame` automatically.
   - Supports `--conn` short connection handling, connection pooling, and `--plot`.
2. Provide example integrations:
   - `examples/fastapi_app` — small FastAPI app using SQLAlchemy + MariaDB.
   - `examples/langchain_retriever.py` — pattern for using MariaDB as a retriever backend.
3. Devops-ready:
   - Dockerfile for app + notebook use.
   - Kubernetes manifest (Deployment + Service).
   - GitHub Actions CI (lint + tests + build).
4. Deliverables: runnable code, tests, README, and a zipped repo ready for a GitHub import.

## Why this helps MariaDB adoption
- Low barrier to entry for data scientists to query MariaDB in notebooks.
- Clear, reproducible examples for web/backend teams (FastAPI).
- Patterns for AI frameworks and app deployment.

## Quick start (local)
Requirements:
- Python 3.9+
- MariaDB server or Docker image (see examples/ for docker-compose)
- Optionally JupyterLab or Jupyter Notebook

1. Create venv:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Install the extension locally:
   ```bash
   pip install -e .
   jupyter console --existing  # or open jupyter notebook
   ```
3. In a notebook:
   ```python
   %load_ext ipymariadb.magic
   %%mariadb --conn "user=root password=pass host=localhost database=test"
   SELECT * FROM users LIMIT 10;
   ```
4. See `examples/` for FastAPI + LangChain patterns and Docker/Kubernetes manifests.

## Files included
- `ipymariadb/` : package with the IPython magics and helper
- `examples/fastapi_app/` : FastAPI app connecting to MariaDB
- `examples/langchain_retriever.py` : example pattern for LLM toolchains
- `Dockerfile`, `k8s/`, `.github/workflows/ci.yml`
- Tests in `tests/`

## References
Official MariaDB Connector/Python docs and ipython-sql inspiration were consulted. See:
- MariaDB Connector/Python docs. (official). 
- ipython-sql (ipython `%sql` magic) repository and forks.

