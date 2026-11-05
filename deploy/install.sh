#!/usr/bin/env bash
set -euo pipefail

if [[ ${EUID} -ne 0 ]]; then
  echo "Lance ce script avec sudo."
  exit 1
fi

repo_dir=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
app_dir=/opt/azoth-pi-photo
boot_config=/boot/firmware/config.txt
[[ -f /boot/config.txt ]] && boot_config=/boot/config.txt

apt-get update
apt-get install -y --no-install-recommends \
  python3-picamera2 python3-pygame python3-numpy python3-pil \
  python3-gpiozero python3-smbus i2c-tools rsync git \
  openssh-server avahi-daemon tmux htop

raspi-config nonint do_i2c 0
raspi-config nonint do_ssh 0
if ! grep -q '^dtoverlay=vc4-kms-dsi-waveshare-panel,4_0_inch' "$boot_config"; then
  printf '\n# Azoth Pi Photo appliance\ncamera_auto_detect=1\ndtparam=i2c_arm=on\ngpu_mem=128\nmax_framebuffers=2\ndtoverlay=vc4-kms-v3d\ndtoverlay=vc4-kms-dsi-waveshare-panel,4_0_inch\n' >> "$boot_config"
fi

install -d -o pi -g pi "$app_dir" /home/pi/Pictures/AzothPiPhoto
rsync -a --delete --exclude .git "$repo_dir/" "$app_dir/"
chown -R pi:pi "$app_dir" /home/pi/Pictures/AzothPiPhoto
usermod -aG i2c,gpio,video,render pi
install -m 0644 "$app_dir/deploy/azoth-pi-photo.service" /etc/systemd/system/azoth-pi-photo.service
install -m 0755 "$app_dir/deploy/azoth-status" /usr/local/bin/azoth-status
install -m 0755 "$app_dir/deploy/azoth-update" /usr/local/bin/azoth-update
install -m 0755 "$app_dir/deploy/azoth-healthcheck" /usr/local/bin/azoth-healthcheck
install -m 0644 "$app_dir/deploy/azoth-healthcheck.service" /etc/systemd/system/azoth-healthcheck.service
install -m 0644 "$app_dir/deploy/azoth-healthcheck.timer" /etc/systemd/system/azoth-healthcheck.timer
systemctl daemon-reload
systemctl enable azoth-pi-photo.service
systemctl enable azoth-healthcheck.timer
systemctl enable ssh avahi-daemon

echo "Installation terminee. Redemarre le Pi pour activer l'ecran DSI et I2C."
