# Wildcard Prompt Node v1

## Summary

Build a single ComfyUI custom node that takes a prompt template, resolves `__wildcard__` tokens from text files in a user-specified folder, and outputs both the final prompt and the resolved seed. The node should feel like a normal prompt/seed node in ComfyUI: it keeps a built-in seed widget with `control_after_generate`, and it also accepts an optional upstream seed override.

## Key Changes

- Add a custom node package entrypoint in this plugin folder with `NODE_CLASS_MAPPINGS` and a display name mapping.
- Implement one node, `Wildcard Prompt`, with:
  - Required `prompt` as multiline `STRING` with `dynamicPrompts: True`
  - Required `seed` as `INT` widget with `control_after_generate: True`
  - Required `wildcard_path` as `STRING` path field
  - Optional `seed_override` as `INT`; when connected, it overrides the widget seed for that execution
- Return:
  - `STRING`: fully resolved prompt
  - `INT`: actual seed used
- Wildcard resolution behavior:
  - Match tokens of the form `__key__`
  - Resolve `key` to `<wildcard_path>/key.txt`
  - Read non-empty lines, choose one deterministically from the effective seed, and replace each token occurrence
  - Support multiple wildcard occurrences in one prompt
  - If a referenced file is missing or has no usable lines, raise an error
- Seed behavior:
  - If `seed_override` is connected, use it
  - Otherwise use the widget seed value
  - Rely on ComfyUI’s built-in `control_after_generate` for `fixed`, `inc`, `dec`, and `random`

## Test Plan

- Static smoke test: ComfyUI can import the package and register the node
- Prompt cases:
  - No wildcards returns the original prompt unchanged
  - One wildcard resolves from the correct file
  - Multiple different wildcards resolve correctly in one prompt
  - Repeated wildcard tokens in one prompt resolve reproducibly
- Seed cases:
  - Same prompt + same seed + same files gives identical output
  - Different seeds can change selected lines
  - Connected `seed_override` takes precedence over the widget seed
- Failure cases:
  - Missing wildcard file raises a clear error naming the key/path
  - Empty file or file with only blank lines raises a clear error

## Public Interface Notes

- Node inputs:
  - `prompt: STRING`
  - `seed: INT` with `control_after_generate`
  - `wildcard_path: STRING`
  - `seed_override: INT` optional
- Node outputs:
  - `prompt: STRING`
  - `seed: INT`

## Assumptions

- This folder will be used as a normal ComfyUI custom node package
- `wildcard_path` is a literal filesystem path entered in the node for v1
- Wildcard files are flat `*.txt` files in one folder for v1
