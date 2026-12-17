# Hunyuan3D 2.1 (image to textured 3D model), ready to run: packages installed and CUDA add-ons compiled.
# Model weights are not included; they download from Hugging Face on first use.
ARG CUDA=12.4.1

FROM nvidia/cuda:${CUDA}-devel-ubuntu22.04 AS build
ENV DEBIAN_FRONTEND=noninteractive PIP_NO_CACHE_DIR=1 PIP_ROOT_USER_ACTION=ignore \
    TORCH_CUDA_ARCH_LIST="8.0;8.6;8.9;9.0" MAX_JOBS=4
RUN apt-get update && apt-get install -y --no-install-recommends \
      python3 python3-venv python3-dev git wget ca-certificates build-essential \
    && rm -rf /var/lib/apt/lists/*

# Pinned to the commit that was reviewed (no network calls besides Hugging Face downloads).
ARG HUNYUAN_COMMIT=82920d643c0dc2f7bfd7255f45f62d386edfe60c
RUN git clone -q https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1.git /opt/hunyuan3d \
    && cd /opt/hunyuan3d && git checkout -q "$HUNYUAN_COMMIT" && rm -rf .git
WORKDIR /opt/hunyuan3d
COPY hunyuan3d/prepare.py /tmp/prepare.py
ENV PATH=/opt/venv/hunyuan3d/bin:$PATH
RUN python3 -m venv /opt/venv/hunyuan3d \
    && pip install -q -U pip wheel setuptools \
    && python /tmp/prepare.py \
    && pip install -q torch==2.5.1 torchvision==0.20.1 --index-url https://download.pytorch.org/whl/cu124 \
    && pip install -q --no-build-isolation -r requirements.txt hf_transfer
# pytorch-lightning 1.9 still imports pkg_resources, which setuptools 81+ removed.
RUN pip uninstall -y -q torchaudio 2>/dev/null; pip install -q "setuptools<70" \
    && python -c "import torch, torchvision, pkg_resources; print(torch.__version__)"
RUN cd hy3dpaint/custom_rasterizer && pip install -q --no-build-isolation . && rm -rf build
RUN cd hy3dpaint/DifferentiableRenderer && bash compile_mesh_painter.sh && ls mesh_inpaint_processor*.so
RUN mkdir -p hy3dpaint/ckpt \
    && wget -q https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth -P hy3dpaint/ckpt \
    && pip freeze > /opt/hunyuan3d/versions.txt

FROM nvidia/cuda:${CUDA}-runtime-ubuntu22.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
      python3 openssh-server ca-certificates wget git tar \
      libgl1 libegl1 libglib2.0-0 libxrender1 libxi6 libxkbcommon0 libsm6 libxxf86vm1 libxfixes3 libgomp1 \
    && rm -rf /var/lib/apt/lists/*
COPY --from=build /opt /opt
# SSH sessions don't see Docker ENV, so jobs call the tool's Python by name. (A wrapper, not a symlink: a
# symlinked venv Python doesn't find its venv.)
RUN printf '#!/bin/sh\nexec /opt/venv/hunyuan3d/bin/python "$@"\n' > /usr/local/bin/hunyuan3d-python \
    && chmod +x /usr/local/bin/hunyuan3d-python \
    && hunyuan3d-python -c "import torch, diffusers, transformers, trimesh, pymeshlab, rembg, xatlas, pytorch_lightning, open3d, cupy, omegaconf, timm; print('imports ok', torch.__version__)"
COPY common/start.sh /start.sh
ARG VERSION=dev
RUN echo "hunyuan3d $VERSION" > /opt/toolbox-version
CMD ["/start.sh"]
