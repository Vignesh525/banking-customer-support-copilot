import json
from pathlib import Path

BASE_DIR = Path(__file__).parent

def load_registry():
    with open(BASE_DIR / "skill_registry.json") as f:
        return json.load(f)["skills"]

def load_skill(path):
    with open(BASE_DIR / path, encoding="utf-8") as f:
        return f.read()