#!/bin/bash -e

on_chroot <<'EOF'
install -d -o pi -g pi /home/pi/Pictures/AzothPiPhoto
chown -R pi:pi /opt/azoth-pi-photo /home/pi/Pictures/AzothPiPhoto
usermod -aG i2c,gpio,video,render pi
install -m 0644 /opt/azoth-pi-photo/deploy/azoth-pi-photo.service /etc/systemd/system/azoth-pi-photo.service
install -m 0755 /opt/azoth-pi-photo/deploy/azoth-status /usr/local/bin/azoth-status
install -m 0755 /opt/azoth-pi-photo/deploy/azoth-update /usr/local/bin/azoth-update
raspi-config nonint do_i2c 0
systemctl enable azoth-pi-photo.service ssh avahi-daemon
EOF
