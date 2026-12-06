FROM python:3.12-slim

RUN apt-get update && apt-get upgrade -y && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# 1. Upgrade pip and tools FIRST (cached forever unless you change this line)

# 2. Copy ONLY pyproject.toml (cached until dependencies change)
COPY pyproject.toml ./

# 3. Copy the actual code LAST (invalidates cache only when code changes)
COPY dosak/ ./dosak/

# 4. Install the package
RUN pip install --no-cache-dir --upgrade pip
RUN pip install --no-cache-dir --upgrade pip setuptools wheel
RUN pip install --no-cache-dir .
RUN pip install --no-cache-dir "setuptools>=78.1.1"
RUN pip list | grep setuptools

ENTRYPOINT ["dosak"]
CMD ["--help"]