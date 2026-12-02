#!/usr/bin/env bash
set -euo pipefail
python3 -m pip install -q --no-build-isolation --no-deps -e . 2>/dev/null || true
