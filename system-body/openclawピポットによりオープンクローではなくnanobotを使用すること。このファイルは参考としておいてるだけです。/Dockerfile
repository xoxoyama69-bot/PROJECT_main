# ============================================================
# NEXUS Body — OpenClaw Agent Container
# Node.js 22+ required for openclaw
# ============================================================
# ピポットによりオープンクローではなくnanobotを使用すること。このファイルは参考としておいてるだけです。

FROM node:22-slim

# Install minimal system dependencies
RUN apt-get update && apt-get install -y \
    git \
    curl \
    jq \
    python3 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install OpenClaw CLI
RUN npm install -g openclaw@latest

# Create workspace mount point
RUN mkdir -p /app/workspace

# Environment
ENV OPENCLAW_HOME=/root/.openclaw
ENV PATH=$PATH:/root/.openclaw/bin

# Default: show help (override in docker-compose)
ENTRYPOINT ["openclaw"]
CMD ["--help"]
