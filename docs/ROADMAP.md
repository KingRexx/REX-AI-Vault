# Roadmap

1. Inventory: verify installed models and record source, license, quantization and memory requirements.
2. Benchmark: measure latency, throughput, peak RAM/VRAM and task quality on consumer hardware.
3. Runtime adapters: integrate local inference backends with consistent interfaces.
4. Model discovery: review upstream releases, validate metadata, and track changes.
5. Interface: build a unified local dashboard after backend validation.

## Current usage

From the repository root, run `python tools/inventory.py` for the curated registry or `python tools/inventory.py --ollama` for the running local Ollama service. Python 3.10+ recommended; no third-party packages required.

The registry starts empty because installed models and licensing have not been verified. Keep credentials, private data, and weights outside this public repository. Project licensing remains to be selected.
