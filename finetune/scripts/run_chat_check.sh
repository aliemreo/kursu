#!/usr/bin/env bash
# Run the turn-based chat check (scripts/chat_check.py) with logs in outputs/chat_check_<tag>.log.
# Usage (from WSL): bash scripts/run_chat_check.sh <tag> <name=adapter> [<name=adapter> ...]   (base= for the base model)
set -u
cd "$(dirname "$0")/.."
TAG=$1; shift
~/venvs/kursu/bin/python -u -I scripts/chat_check.py --tag "$TAG" --models "$@" > "outputs/chat_check_$TAG.log" 2>&1
