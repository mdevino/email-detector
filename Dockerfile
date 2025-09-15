# Base layer
FROM registry.access.redhat.com/ubi9/ubi-minimal AS base
RUN microdnf update -y && \
    microdnf install -y --nodocs \
        python-pip python-devel && \
    pip install --upgrade --no-cache-dir pip wheel && \
    microdnf clean all

# Build layer
FROM base AS builder
COPY ./requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt


# Release layer
FROM builder
WORKDIR /app
COPY ./*.py /app

ENV SERVER_WORKERS=1

EXPOSE 8001

CMD ["fastapi", "run", "app.py", "--port", "8001"]