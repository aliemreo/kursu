# The study room's search service in bm25 mode (app/api.py, ADR 0012): no torch, no models, no GPU.
# The data is not in the image: mount the serve bundle (scripts/build_serve.sh or scripts/05_pack_serve.py)
# read-only at /bundle. The service has no authentication; it listens on 0.0.0.0 inside the container only so the
# compose network can reach it. Never publish its port.
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    RAG_MODE=bm25 \
    RAG_HOST=0.0.0.0 \
    RAG_PORT=8092 \
    RAG_DATA_DIR=/bundle \
    RAG_IN_CONTAINER=1

WORKDIR /app
COPY requirements-serve.txt .
RUN pip install -r requirements-serve.txt \
    && useradd --system --uid 10001 --no-create-home --shell /usr/sbin/nologin rag
COPY configs ./configs
COPY scripts ./scripts
COPY app ./app

USER rag
EXPOSE 8092
CMD ["python", "app/api.py"]
