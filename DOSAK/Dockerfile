# --- Stage 2: Final Image ---
FROM python:3.12-slim

RUN apt-get update && apt-get upgrade -y && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# 1. Upgrade pip just to be safe
RUN pip install --no-cache-dir --upgrade pip

# Copy ONLY the built wheel file from Stage 1
COPY --from=builder /app/dist/*.whl ./

# 2. Install the wheel file (this does NOT install setuptools)
RUN pip install --no-cache-dir *.whl

# 3. 👇 THE FINAL NAIL IN THE COFFIN
# We don't need setuptools to RUN the app. Delete the entire directory!
RUN rm -rf /usr/local/lib/python3.12/site-packages/setuptools* \
           /usr/local/lib/python3.12/site-packages/pkg_resources*

ENTRYPOINT ["dosak"]
CMD ["--help"]