#!/usr/bin/env bash
# Synthetic fixture with an intentionally hardcoded private path.
set -euo pipefail
cat /home/alice/.secrets/token
