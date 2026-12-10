#!/bin/bash -e
# Final cleanup pass: strip everything the appliance does not need so the
# image stays as small as possible and kind to the microSD (no writes to it
# at runtime: volatile journal, no swap, no apt timers).

# --- APT --------------------------------------------------------------------
rm -rf "${ROOTFS_DIR}/var/lib/apt/lists/"*
rm -f  "${ROOTFS_DIR}/var/cache/apt/archives/"*.deb
rm -f  "${ROOTFS_DIR}/var/cache/apt/"*.bin

# --- Man pages / docs --------------------------------------------------------
rm -rf "${ROOTFS_DIR}/usr/share/man/"*
rm -rf "${ROOTFS_DIR}/usr/share/groff/"*
rm -rf "${ROOTFS_DIR}/usr/share/info/"*
find "${ROOTFS_DIR}/usr/share/doc" -mindepth 1 -depth -type f ! -iname 'copyright*' -delete 2>/dev/null || true

# --- Logs --------------------------------------------------------------------
rm -rf "${ROOTFS_DIR}/var/log/journal/"*
find "${ROOTFS_DIR}/var/log" -type f \( -name '*.gz' -o -name '*.xz' -o -name '*.[0-9]' \) -delete 2>/dev/null || true

# Volatile journald: logs stay in RAM only, nothing is written to the microSD.
install -d -m 0755 "${ROOTFS_DIR}/etc/systemd/journald.conf.d"
cat > "${ROOTFS_DIR}/etc/systemd/journald.conf.d/00-volatile.conf" <<'EOF'
[Journal]
Storage=volatile
RuntimeMaxUse=16M
EOF

# --- Swap --------------------------------------------------------------------
# dphys-swapfile is disabled in the chroot step; remove the swap file itself.
rm -f "${ROOTFS_DIR}/var/lib/dphys-swapfile"

# --- SSH host keys -----------------------------------------------------------
# Removed so each flashed card generates its own keys at first boot.
rm -f "${ROOTFS_DIR}/etc/ssh/ssh_host_"*
