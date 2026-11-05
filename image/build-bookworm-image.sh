#!/usr/bin/env bash
# Build an Azoth Pi Photo image with official Raspberry Pi pi-gen.
# Run from an ext4 filesystem in Ubuntu/WSL2, never from an NTFS mount.
set -euo pipefail

project_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
build_root=${AZOTH_BUILD_DIR:-"$HOME/azoth-pi-gen"}
output_dir="$project_root/image/output"

: "${AZOTH_PI_PASSWORD:?Set a unique password in AZOTH_PI_PASSWORD.}"
: "${AZOTH_PI_SSH_PUBLIC_KEY:?Set your public SSH key in AZOTH_PI_SSH_PUBLIC_KEY.}"

if [[ "$project_root" == /mnt/* ]]; then
  echo "Run from the Linux filesystem, for example ~/src/azoth-pi-photo; pi-gen cannot build on NTFS."
  exit 2
fi

if [[ ! -d "$build_root/.git" ]]; then
  git clone --branch bookworm-arm64 https://github.com/RPi-Distro/pi-gen.git "$build_root"
fi

cd "$build_root"
git fetch origin bookworm-arm64
git checkout --force bookworm-arm64
rm -rf stage-azoth
cp -a "$project_root/image/pi-gen/stage-azoth" ./stage-azoth
rm -rf stage-azoth/00-azoth/files/azoth-pi-photo
mkdir -p stage-azoth/00-azoth/files/azoth-pi-photo
rsync -a --delete --exclude .git --exclude image/output/ "$project_root/" stage-azoth/00-azoth/files/azoth-pi-photo/

password_hash=$(openssl passwd -6 "$AZOTH_PI_PASSWORD")
cat > config <<EOF
IMG_NAME='azoth-pi-photo-bookworm-arm64'
PI_GEN_RELEASE='Azoth Pi Photo'
RELEASE='bookworm'
TARGET_HOSTNAME='azoth-pi-photo'
FIRST_USER_NAME='pi'
FIRST_USER_PASS='$password_hash'
DISABLE_FIRST_BOOT_USER_RENAME=1
ENABLE_SSH=1
PUBKEY_ONLY_SSH=1
PUBKEY_SSH_FIRST_USER='$AZOTH_PI_SSH_PUBLIC_KEY'
WPA_COUNTRY='FR'
LOCALE_DEFAULT='fr_FR.UTF-8'
KEYBOARD_KEYMAP='fr'
KEYBOARD_LAYOUT='French'
TIMEZONE_DEFAULT='Europe/Paris'
DEPLOY_COMPRESSION='xz'
COMPRESSION_LEVEL='6'
STAGE_LIST='stage0 stage1 stage2 stage-azoth'
EOF

touch stage2/SKIP_IMAGES
touch stage3/SKIP stage4/SKIP stage5/SKIP
PRESERVE_CONTAINER=1 ./build-docker.sh

mkdir -p "$output_dir"
rsync -a deploy/ "$output_dir/"
echo "Image ready in $output_dir"
