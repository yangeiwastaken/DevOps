FROM python:3.12-slim

RUN apt-get update && apt-get upgrade -y && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY pyproject.toml ./
COPY dosak/ ./dosak/

RUN pip install --no-cache-dir --upgrade pip
RUN pip install --no-cache-dir --upgrade "setuptools>=78.1.1" wheel
RUN pip install --no-cache-dir .
RUN rm -rf /usr/local/lib/python3.12/site-packages/setuptools/_vendor
RUN pip install --no-cache-dir --force-reinstall "setuptools>=78.1.1"

ENTRYPOINT ["dosak"]
CMD ["--help"]