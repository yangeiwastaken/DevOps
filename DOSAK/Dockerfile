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

# 1. Uninstall the vulnerable system setuptools FIRST
# We use '|| true' because if it's already gone, we don't want the build to fail
RUN pip uninstall -y setuptools || true

# 2. Install the secure version globally
RUN pip install --no-cache-dir --upgrade pip "setuptools>=78.1.1" wheel

# Copy ONLY the built wheel file from Stage 1
COPY --from=builder /app/dist/*.whl ./

# 3. Install the wheel file
RUN pip install --no-cache-dir *.whl

ENTRYPOINT ["dosak"]
CMD ["--help"]