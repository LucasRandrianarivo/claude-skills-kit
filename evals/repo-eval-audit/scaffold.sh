#!/bin/bash
# Copies this case's fixture repository into the agent's working directory.
set -e
here="$(cd "$(dirname "$0")" && pwd)"
cp -R "$here/fixture/." .
