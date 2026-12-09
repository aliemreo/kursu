#!/usr/bin/env bash
cd "$(dirname "$0")/.." && ~/venvs/kursu/bin/python -u -I scripts/explore/decoding_test.py > outputs/eval/decoding_test.log 2>&1
echo "=== exit $? $(date '+%F %T')" >> outputs/eval/decoding_test.log
