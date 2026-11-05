#!/bin/bash -e

install -d "${ROOTFS_DIR}/opt/azoth-pi-photo"
cp -a files/azoth-pi-photo/. "${ROOTFS_DIR}/opt/azoth-pi-photo/"

boot_config="${ROOTFS_DIR}/boot/firmware/config.txt"
if [[ ! -f "$boot_config" ]]; then
  boot_config="${ROOTFS_DIR}/boot/config.txt"
fi
if ! grep -q '^dtoverlay=vc4-kms-dsi-waveshare-panel,4_0_inch' "$boot_config"; then
  cat >> "$boot_config" <<'EOF'

# Azoth Pi Photo: Waveshare 4inch DSI LCD
dtoverlay=vc4-kms-v3d
dtoverlay=vc4-kms-dsi-waveshare-panel,4_0_inch
EOF
fi
