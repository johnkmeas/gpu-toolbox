# GPU toolbox

Ready-to-run container images for rented GPU jobs (RunPod and similar). Each image has its tool's
packages installed and CUDA add-ons compiled, so a job starts working as soon as the machine boots.

| Image | Tool | Python |
| --- | --- | --- |
| `ghcr.io/johnkmeas/gpu-toolbox-hunyuan3d` | [Hunyuan3D 2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1): picture to textured 3D model, code at `/opt/hunyuan3d` | `hunyuan3d-python` |
| `ghcr.io/johnkmeas/gpu-toolbox-flux` | diffusers picture models such as FLUX.2 klein | `flux-python` |

Tags: `latest` and the commit SHA. Pin a job to the SHA tag.

## What is and isn't inside

- Software only. No model weights, photos, keys or tokens. Weights download from Hugging Face on first use.
- Packages come from PyPI and download.pytorch.org only; the package-mirror lines in Hunyuan3D's
  requirements are removed at build time (`hunyuan3d/prepare.py`).
- Hunyuan3D is pinned to a reviewed commit. Its Blender dependency is left out (OBJ-to-GLB conversion is done
  elsewhere); pass `save_glb=False` to its texture pipeline.
- Each image records its exact package versions in `versions.txt`.

## Starting a container

`/start.sh` adds the SSH key given in `PUBLIC_KEY` (RunPod sets it), starts sshd on port 22 and waits.
SSH sessions don't see Docker `ENV`, so call the tools by name: `hunyuan3d-python`, `flux-python`.

## Adding a tool

Add `TOOL/Dockerfile` (start from `nvidia/cuda:12.4.1-runtime-ubuntu22.04`, compile in a `-devel` stage if
needed, copy `common/start.sh`), add `TOOL` to the matrix in `.github/workflows/build.yml`, and push.

## Licences

This repository's build files: MIT. Hunyuan3D 2.1 is under the Tencent Hunyuan 3D 2.1 Community License
(non-commercial; see `/opt/hunyuan3d/LICENSE` in the image). FLUX.2 klein 4B weights: Apache-2.0.
