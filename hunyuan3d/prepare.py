# Build step: make the pinned Hunyuan3D 2.1 checkout install cleanly from PyPI.
# - drop the package-mirror lines (we only use PyPI and download.pytorch.org)
# - drop the web demo packages and bpy (bpy 4.0 is gone from PyPI; it only converts OBJ to GLB, done elsewhere)
# - make `import bpy` optional so the texture pipeline loads without it
import re

with open("requirements.txt") as f:
    lines = f.read().splitlines()
skip = re.compile(r"mirrors\.|^(gradio|fastapi|uvicorn|pythreejs|deepspeed|tb_nightly|bpy)\b")
kept = [line for line in lines if not skip.search(line.strip())]
assert not any("mirrors" in line or "index-url" in line for line in kept), "a package mirror is still listed"
with open("requirements.txt", "w") as f:
    f.write("\n".join(kept) + "\n")

path = "hy3dpaint/DifferentiableRenderer/mesh_utils.py"
with open(path) as f:
    source = f.read()
assert source.count("\nimport bpy\n") == 1
with open(path, "w") as f:
    f.write(source.replace("\nimport bpy\n", "\ntry:\n    import bpy\nexcept ImportError:\n    bpy = None\n"))
print("requirements:", len(kept), "lines; bpy optional")
