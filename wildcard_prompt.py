import random
import re
from pathlib import Path


WILDCARD_PATTERN = re.compile(r"__([A-Za-z0-9][A-Za-z0-9_-]*)__")
SEED_MAX = 0xFFFFFFFFFFFFFFFF


class WildcardPrompt:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "prompt": (
                    "STRING",
                    {
                        "multiline": True,
                        "dynamicPrompts": True,
                        "tooltip": "Prompt template used when no external prompt input is connected.",
                    },
                ),
                "seed": (
                    "INT",
                    {
                        "default": 0,
                        "min": 0,
                        "max": SEED_MAX,
                        "control_after_generate": True,
                        "tooltip": "Seed used for deterministic wildcard selection when no external seed input is connected.",
                    },
                ),
                "wildcard_path": (
                    "STRING",
                    {
                        "default": "",
                        "tooltip": "Filesystem path to a folder containing wildcard .txt files.",
                    },
                ),
            },
            "optional": {
                "string_in": (
                    "STRING",
                    {
                        "forceInput": True,
                        "tooltip": "Optional external string input. When connected, it overrides the prompt text field.",
                    },
                ),
            },
        }

    RETURN_TYPES = ("STRING", "INT")
    RETURN_NAMES = ("STRING", "USED_SEED")
    FUNCTION = "generate"
    CATEGORY = "utils/text"
    DESCRIPTION = "Resolves prompt wildcards from text files using a deterministic seed."
    SEARCH_ALIASES = ["wildcard", "prompt wildcard", "dynamic prompt", "text wildcard"]

    def generate(self, prompt, seed, wildcard_path, string_in=None):
        effective_seed = seed
        effective_prompt = string_in if string_in is not None else prompt
        base_path = self._validate_wildcard_path(wildcard_path)
        rng = random.Random(effective_seed)
        line_cache = {}

        def replace_match(match):
            key = match.group(1)
            choices = self._get_wildcard_lines(base_path, key, line_cache)
            return rng.choice(choices)

        resolved_prompt = WILDCARD_PATTERN.sub(replace_match, effective_prompt)
        return (resolved_prompt, effective_seed)

    def _validate_wildcard_path(self, wildcard_path):
        path_value = wildcard_path.strip()
        if not path_value:
            raise ValueError("wildcard_path must point to a folder containing wildcard text files.")

        path = Path(path_value).expanduser()
        if not path.is_dir():
            raise ValueError(f"Wildcard path does not exist or is not a directory: {path}")

        return path

    def _get_wildcard_lines(self, base_path, key, line_cache):
        if key in line_cache:
            return line_cache[key]

        file_path = base_path / f"{key}.txt"
        if not file_path.is_file():
            raise FileNotFoundError(f"Wildcard file not found for key '{key}': {file_path}")

        lines = [
            line.strip()
            for line in file_path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        if not lines:
            raise ValueError(f"Wildcard file is empty for key '{key}': {file_path}")

        line_cache[key] = lines
        return lines


NODE_CLASS_MAPPINGS = {
    "WildcardPrompt": WildcardPrompt,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "WildcardPrompt": "Wildcard Prompt",
}
