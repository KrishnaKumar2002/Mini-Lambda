FROM ubuntu:22.04

RUN apt-get update \
    && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
        python3 \
        python3-venv \
        python3-distutils \
        build-essential \
        e2fsprogs \
        systemd \
    && rm -rf /var/lib/apt/lists/*

RUN useradd -m runner
RUN mkdir -p /workspace
WORKDIR /workspace

COPY guest /workspace/guest

RUN chown -R runner:runner /workspace

USER runner
ENV PATH="/usr/bin:$PATH"
