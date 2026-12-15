"""Resolve the local narration credential without persisting it in the checkout."""
from functools import lru_cache
import os
import subprocess
import sys


@lru_cache(maxsize=1)
def narration_key():
    key = os.environ.get("XAI_API_KEY", "").strip()
    if not key and sys.platform == "darwin":
        result = subprocess.run(
            ["/usr/bin/security", "find-generic-password", "-s",
             "clarkhuang.github.io.xai-tts", "-a", "narration", "-w"],
            text=True, capture_output=True,
        )
        if result.returncode == 0:
            key = result.stdout.strip()
    if not key:
        raise SystemExit("Set XAI_API_KEY or configure the project narration key in Keychain.")
    return key
