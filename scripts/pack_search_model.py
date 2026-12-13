"""Optional rebuild of the public, quantized English word table. Standard library only."""
import base64
import hashlib
import json
from pathlib import Path
import re
import struct
import urllib.request

REV = "bf8b056651a2c21b8d2565580b8569da283cab23"
BASE = f"https://huggingface.co/minishlab/potion-base-8M/resolve/{REV}/"
WIDTH = 128


def read(name, digest):
    with urllib.request.urlopen(BASE + name, timeout=120) as response:
        data = response.read()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"Checksum mismatch for {name}")
    return data


def main():
    tokens = json.loads(read("tokenizer.json", "e67e803f624fb4d67dea1c730d06e1067e1b14d830e2c2202569e3ef0f70bb50"))
    weights = read("model.safetensors", "f65d0f325faadc1e121c319e2faa41170d3fa07d8c89abd48ca5358d9a223de2")
    offset = 8 + struct.unpack_from("<Q", weights)[0]
    rows = {}
    for word, number in tokens["model"]["vocab"].items():
        if not re.fullmatch("[a-z0-9]{2,}", word):
            continue
        values = struct.unpack_from(f"<{WIDTH}f", weights, offset + 256 * 4 * number)
        scale = max(map(abs, values)) or 1
        packed = bytes(round(127 * x / scale) % 256 for x in values)
        rows[word] = base64.b64encode(packed).decode()
    model = {"id": "potion-8m-en-128-v1", "revision": REV, "width": WIDTH, "words": rows}
    output = Path(__file__).resolve().parents[1] / "assets/search-model.json"
    output.write_text(json.dumps(model, separators=(",", ":")) + "\n")
    print(len(rows), "words,", output.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
