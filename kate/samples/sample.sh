#!/usr/bin/env bash
# shellcheck disable=SC2034
readonly VERSION="1.0.0"            # Variable, String roles
if [[ -n "${DEBUG:-}" ]]; then      # ControlFlow, Variable
  echo "debug on"                   # BuiltIn echo, String
else
  exit 1                            # BuiltIn exit, DecVal
fi