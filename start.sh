#!/bin/sh
set -e
xvfb-run -a python src/main.py "$@"
