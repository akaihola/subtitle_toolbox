#!/usr/bin/env bash

set -v

errors=0

if ! git diff --quiet pyproject.toml; then
    uv pip install -e '.' || errors=$?
fi

uv run subtitle_toolbox --help || errors=$?
uv run subtitle_toolbox --show-config || errors=$?

exit $errors
