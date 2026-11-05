#!/usr/bin/env bash
# Builds a first-boot provisioning image from an official Raspberry Pi OS image.
set -euo pipefail

if [[ $# -ne 2 ]]; then
  echo "Usage: $0 <raspios-bookworm-lite.img.xz> <output.img.xz>"
  exit 64
fi

source_image=$1
output_image=$2
work_dir=$(mktemp -d)
trap 'rm -rf "$work_dir"' EXIT

echo "This release builder is intentionally a guardrail."
echo "Use it only after the reference microSD has passed every hardware test."
echo "Source: $source_image"
echo "Output: $output_image"
echo "Next implementation step: pi-gen custom stage or a mounted-image provisioning step."
exit 1
