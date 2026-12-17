# FLUX.2 klein and other diffusers picture models, ready to run. Weights download from Hugging Face on first use.
# Ubuntu 24.04 for Python 3.12: current diffusers needs 3.11 or newer.
FROM nvidia/cuda:12.6.3-runtime-ubuntu24.04
ENV DEBIAN_FRONTEND=noninteractive PIP_NO_CACHE_DIR=1 PIP_ROOT_USER_ACTION=ignore
RUN apt-get update && apt-get install -y --no-install-recommends \
      python3 python3-venv openssh-server ca-certificates wget git tar libgl1 libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*
RUN python3 -m venv /opt/venv/flux \
    && /opt/venv/flux/bin/pip install -q -U pip \
    && /opt/venv/flux/bin/pip install -q torch==2.9.1 torchvision==0.24.1 --index-url https://download.pytorch.org/whl/cu126 \
    && /opt/venv/flux/bin/pip install -q diffusers==0.43.0 transformers accelerate hf_transfer pillow numpy sentencepiece \
    && /opt/venv/flux/bin/pip freeze > /opt/venv/flux/versions.txt \
    && printf '#!/bin/sh\nexec /opt/venv/flux/bin/python "$@"\n' > /usr/local/bin/flux-python \
    && chmod +x /usr/local/bin/flux-python \
    && flux-python -c "import torch, diffusers; from diffusers import DiffusionPipeline; print('imports ok', torch.__version__, diffusers.__version__)"
COPY common/start.sh /start.sh
ARG VERSION=dev
RUN echo "flux $VERSION" > /opt/toolbox-version
CMD ["/start.sh"]
