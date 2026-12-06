# 1. Start with a lightweight Python image
FROM python:3.12-slim

RUN apt-get update && apt-get upgrade -y && rm -rf /var/lib/apt/lists/*

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy only the requirements/dependency files first (for caching)
COPY pyproject.toml ./

# 4. Copy the rest of your project files
COPY dosak/ ./dosak/

RUN pip install --no-cache-dir --upgrade pip wheel setuptools
# 5. Install your tool and its dependencies
RUN pip install --no-cache-dir .

# 6. Set the entrypoint (how the container should run dosak)
ENTRYPOINT ["dosak"]

# 7. Default command if none is provided
CMD ["--help"]