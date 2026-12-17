#!/bin/bash
# Bring-up ramdisk: Alpine minirootfs plus dropbear and kexec-tools, SSH over the USB ethernet gadget. Run as root on Linux.
#   bringup/mkramdisk.sh OUT.cpio.gz
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
out=$(realpath -m "${1:?output file}")
ver=3.25.1
mirror=https://dl-cdn.alpinelinux.org/alpine/v3.25
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
curl -fsSLO "$mirror/releases/aarch64/alpine-minirootfs-$ver-aarch64.tar.gz"
curl -fsSL "$mirror/releases/aarch64/alpine-minirootfs-$ver-aarch64.tar.gz.sha256" | sha256sum -c -
apk_tools=$(curl -fsSL "$mirror/main/x86_64/" | grep -o 'apk-tools-static-[0-9][^"<]*\.apk' | head -1)
curl -fsSL -o apk.tgz "$mirror/main/x86_64/$apk_tools"
mkdir apk && tar -xzf apk.tgz -C apk 2>/dev/null
mkdir root && tar -xzf "alpine-minirootfs-$ver-aarch64.tar.gz" -C root
apk/sbin/apk.static --root root --arch aarch64 --no-scripts --no-cache --allow-untrusted \
  -X "$mirror/main" -X "$mirror/community" add dropbear kexec-tools
install -d -m 700 root/root/.ssh
install -m 600 "$here/authorized_keys" root/root/.ssh/authorized_keys
install -m 755 "$here/init" root/init
(cd root && find . | cpio -o -H newc --owner 0:0 2>/dev/null | gzip -9 > "$out")
ls -l "$out"
