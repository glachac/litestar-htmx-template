# Word Game Starter (Litestar + HTMX + uv)

A minimal starter template for a word-based web game using:

- Litestar backend
- HTMX frontend
- daisyUI for UI styling
- uv for dependency management
- Docker for deployment
- External OpenAPI example (JSONPlaceholder)

## Run locally

```bash
# Using just
just run

# Or manually
uv sync
uv run uvicorn app.main:app --host 0.0.0.0 --port 8000
```


## What’s new

This project now uses `daisyUI` for lightweight Tailwind-compatible component styling. The templates load daisyUI from a CDN so button, card, and form classes like `btn`, `card`, and `input-bordered` are available out of the box.

## About the `justfile`

The `justfile` is a small task runner for this project. It defines common commands so you can avoid typing long shell commands manually.

- `just` or `just default` shows the available task list.
- `just run` starts the app locally using `uv` and `uvicorn`.
- `just build` builds the Docker image using `docker compose build`.
- `just up` starts the Docker services in detached mode.
- `just down` stops and removes Docker containers.
- `just logs` tails Docker logs.

## Docker

Use Docker Compose to run the app in a container:

```bash
just build
just up
```

Then visit `http://localhost:8000` in your browser.
