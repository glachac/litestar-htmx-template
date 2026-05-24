default:
    just --list

# Run locally without Docker
run:
    uv sync
    uv run uvicorn app.main:app --host 0.0.0.0 --port 8000


# Build the Docker image
build:
    docker compose build

# Start the service
up:
    docker compose up -d --build

# Stop and remove containers
down:
    docker compose down

# View logs
logs:
    docker compose logs -f
