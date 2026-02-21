FROM python:3.12-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    git \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install uv for fast package management
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

# Install Nanobot from source (to get latest features including MCP)
RUN uv pip install --system "git+https://github.com/HKUDS/nanobot.git"

# Set up environment
ENV PYTHONUNBUFFERED=1

# Default command
CMD ["nanobot", "status"]
