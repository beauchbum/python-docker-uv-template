# Python Docker + uv Template

A production-ready template for Python projects using Docker and [uv](https://github.com/astral-sh/uv) for fast, reliable dependency management.

## Features

- **Docker**: Containerized development and deployment
- **uv**: Lightning-fast Python package management
- **Docker Compose**: Easy multi-container orchestration
- **Helper Scripts**: Convenient docker/ scripts for common operations
- **Environment Management**: .env support for configuration
- **Python 3.12**: Latest stable Python version

## Prerequisites

- Docker and Docker Compose installed
- Git (for cloning the repository)

## Quick Start

1. **Clone or use this template**:
   ```bash
   git clone <your-repo-url>
   cd python-docker-uv-template
   ```

2. **Set up environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

3. **Initialize uv and install dependencies locally** (optional, for IDE support):
   ```bash
   # Install uv if you haven't already
   curl -LsSf https://astral.sh/uv/install.sh | sh

   # Initialize project
   uv sync
   ```

4. **Build and start the Docker container**:
   ```bash
   ./docker/setup   # Build the Docker image
   ./docker/start   # Start the container in detached mode
   ```

5. **Run commands inside the container**:
   ```bash
   ./docker/run python src/main.py
   ./docker/run pytest
   ```

## Project Structure

```
.
├── docker/                  # Docker helper scripts
│   ├── setup               # Build Docker image
│   ├── start               # Start containers
│   ├── stop                # Stop containers
│   ├── run                 # Execute commands in container
│   └── logs                # View container logs
├── src/                    # Your Python source code
│   ├── __init__.py
│   └── main.py
├── tests/                  # Your test files
├── .env.example            # Environment variables template
├── .gitignore              # Git ignore rules
├── docker-compose.yml      # Docker Compose configuration
├── Dockerfile              # Docker image definition
├── pyproject.toml          # Project metadata and dependencies
└── README.md               # This file
```

## Docker Helper Scripts

All scripts are located in the `docker/` directory:

- **`./docker/setup`**: Builds the Docker image with all dependencies
- **`./docker/start`**: Starts the container in detached mode
- **`./docker/stop`**: Stops the running container
- **`./docker/run <command>`**: Executes a command inside the container
  - Example: `./docker/run python src/main.py`
  - Example: `./docker/run pytest`
  - Example: `./docker/run bash` (opens a shell)
- **`./docker/logs`**: Shows container logs (with follow)

## Working with Dependencies

### Adding Dependencies

1. **Add to pyproject.toml**:
   ```toml
   [project]
   dependencies = [
       "requests>=2.31.0",
       "pandas>=2.0.0",
   ]
   ```

2. **Sync dependencies**:
   ```bash
   # Locally (if uv installed)
   uv sync

   # In Docker (rebuild required)
   ./docker/setup
   ./docker/start --build
   ```

### Development Dependencies

Add development dependencies (testing, linting, etc.) to the `dev-dependencies` section:

```toml
[tool.uv]
dev-dependencies = [
    "pytest>=7.0.0",
    "ruff>=0.1.0",
]
```

## Development Workflow

### Running Your Application

```bash
# Run the main application
./docker/run python src/main.py

# Run with arguments
./docker/run python src/main.py --arg value
```

### Running Tests

```bash
# Run all tests
./docker/run pytest

# Run specific test file
./docker/run pytest tests/test_example.py

# Run with coverage
./docker/run pytest --cov=src tests/
```

### Interactive Development

```bash
# Open a bash shell in the container
./docker/run bash

# Once inside, you can run any commands:
python src/main.py
pytest
python -m pip list
```

### Viewing Logs

```bash
# Follow logs
./docker/logs

# View logs for specific service
./docker/logs console
```

## Customization

### Changing Python Version

Edit `Dockerfile`:
```dockerfile
FROM python:3.11-slim  # Change to your desired version
```

### Adding System Dependencies

Edit `Dockerfile` to add system packages:
```dockerfile
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    curl \
    build-essential \
    postgresql-client \  # Add your packages here
    && rm -rf /var/lib/apt/lists/*
```

### Modifying Docker Compose

Edit `docker-compose.yml` to:
- Add more services (databases, Redis, etc.)
- Configure ports
- Add volumes
- Set environment variables

Example with PostgreSQL:
```yaml
services:
  console:
    # ... existing config ...
    depends_on:
      - db

  db:
    image: postgres:15
    environment:
      POSTGRES_PASSWORD: postgres
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

## Production Deployment

For production, modify the `docker-compose.yml` or create a separate `docker-compose.prod.yml`:

```yaml
services:
  app:
    build:
      context: .
      dockerfile: Dockerfile
    command: python src/main.py  # Your production command
    env_file:
      - .env.production
    restart: unless-stopped
```

Deploy with:
```bash
docker compose -f docker-compose.prod.yml up -d
```

## Troubleshooting

### Container won't start
```bash
./docker/stop
./docker/setup
./docker/start
```

### Dependencies not updating
```bash
# Rebuild with no cache
docker compose build --no-cache
./docker/start
```

### Permission issues
Make sure the docker scripts are executable:
```bash
chmod +x docker/*
```

## Why uv?

[uv](https://github.com/astral-sh/uv) is a fast Python package installer and resolver written in Rust:

- **10-100x faster** than pip
- **Reliable**: Consistent dependency resolution
- **Compatible**: Works with existing `pyproject.toml`
- **Modern**: Built for contemporary Python workflows

## License

MIT License - feel free to use this template for any project!

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
