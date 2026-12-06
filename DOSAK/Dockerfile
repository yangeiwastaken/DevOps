# --- Stage 1: Build the wheel ---
FROM python:3.12-slim AS builder

WORKDIR /app
COPY pyproject.toml ./
COPY dosak/ ./dosak/

# Build the wheel file
RUN pip install --no-cache-dir --upgrade pip build
RUN python -m build --wheel

# --- Stage 2: Final Image ---
FROM python:3.12-slim

RUN apt-get update && apt-get upgrade -y && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Upgrade pip just to be safe
RUN pip install --no-cache-dir --upgrade pip

# Copy ONLY the built wheel file from Stage 1
COPY --from=builder /app/dist/*.whl ./

# Install the wheel file (this does NOT install setuptools)
RUN pip install --no-cache-dir *.whl

# Delete setuptools and pkg_resources to eliminate the CVE permanently
RUN rm -rf /usr/local/lib/python3.12/site-packages/setuptools* \
           /usr/local/lib/python3.12/site-packages/pkg_resources*

ENTRYPOINT ["dosak"]
CMD ["--help"]