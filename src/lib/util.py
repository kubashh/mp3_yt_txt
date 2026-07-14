import json
import os

def saveFileForce(path: str, data: str):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(data)

def saveJson(path: str, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def readJson(path: str):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)
