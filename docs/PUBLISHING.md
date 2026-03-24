# Publishing Checklist

This package is structured like a standard ComfyUI custom node pack and is ready for repository publishing.

## What Is Already In Place

- `pyproject.toml` with Comfy package metadata
- `LICENSE`
- `requirements.txt`
- `.tracking`
- package entrypoint via `__init__.py`

## Remaining External Steps

1. Put this folder in a real git repository.
2. Add the public repository URL to `pyproject.toml` under `[project.urls]`.
3. Confirm `tool.comfy.PublisherId` matches your actual Comfy Registry publisher id.
4. Tag releases using semantic versions and update `project.version`.
5. Submit or publish the package through the Comfy Registry / ComfyUI-Manager ecosystem.

## Notes

- `PublisherId = "vasyl"` is currently a local default and should be changed if your registry publisher id differs.
- ComfyUI-Manager treats `pyproject.toml` as the package spec file.
- The local `.tracking` file is included so the package already matches the structure used by installed registry-managed node packs.
