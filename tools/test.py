#!/usr/bin/env python3
"""Validate the declarative plugin manifest and assets."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from plugin_assets import asset_files
from plugin_manifest import build_manifest

root = Path(__file__).resolve().parents[1]
manifest_bytes = build_manifest(root / "kiosk-satellite-plugin.json")
manifest = json.loads(manifest_bytes)
assets = asset_files(root)
for name, file_path in assets:
    if name.endswith(".json"):
        json.loads(file_path.read_text(encoding="utf-8"))

print(f"Validated {manifest['id']} {manifest['version']} with {len(assets)} asset(s)")
