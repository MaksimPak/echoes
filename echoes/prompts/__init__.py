from pathlib import Path

import yaml

PROMPTS_DIR = Path(__file__).parent

def load_prompt(name: str) -> dict:
    file = PROMPTS_DIR / f"{name}.yaml"
    with open(file) as f:
        return yaml.safe_load(f)