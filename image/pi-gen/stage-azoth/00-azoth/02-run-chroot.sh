#!/bin/bash -e

on_chroot <<'EOF'
install -d -o pi -g pi /home/pi/Pictures/AzothPiPhoto
chown -R pi:pi /opt/azoth-pi-photo /home/pi/Pictures/AzothPiPhoto
usermod -aG i2c,gpio,video,render pi
install -m 0644 /opt/azoth-pi-photo/deploy/azoth-pi-photo.service /etc/systemd/system/azoth-pi-photo.service
install -m 0755 /opt/azoth-pi-photo/deploy/azoth-status /usr/local/bin/azoth-status
install -m 0755 /opt/azoth-pi-photo/deploy/azoth-update /usr/local/bin/azoth-update
install -m 0755 /opt/azoth-pi-photo/deploy/azoth-healthcheck /usr/local/bin/azoth-healthcheck
install -m 0644 /opt/azoth-pi-photo/deploy/azoth-healthcheck.service /etc/systemd/system/azoth-healthcheck.service
install -m 0644 /opt/azoth-pi-photo/deploy/azoth-healthcheck.timer /etc/systemd/system/azoth-healthcheck.timer
raspi-config nonint do_i2c 0
systemctl enable azoth-pi-photo.service azoth-healthcheck.timer ssh avahi-daemon

# Appliance: disable everything unused (Bluetooth, swap, apt timers...) so
# the boot is fast and nothing wears the microSD.
systemctl disable bluetooth hciuart triggerhappy dphys-swapfile || true
systemctl mask apt-daily.timer apt-daily-upgrade.timer man-db.timer e2scrub_all.timer || true
EOF
