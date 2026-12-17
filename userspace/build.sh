# shellcheck shell=bash
# SPDX-License-Identifier: Unlicense
# The PICO Neo 3's part of overpressure's build/build-userspace.sh, sourced by it (docs/internals/userspace.md).
# Hardware support joins as it is ported; the image is Valve's userspace on the SM8250 layer for now.
# shellcheck disable=SC2034  # build-userspace.sh reads the settings
PREFIX=falconcv3
# The super partition's size: the system image's limit (build-system-image.sh).
SUPER_MIB=6144
HEADSET_MASKS=()
HEADSET_ELF_OPTIONAL=""

headset_snapshot() { :; }
headset_files() { :; }
# the system has to fit super: no headers, docs or foreign locales
headset_system() {
	rm -rf "$T"/usr/include "$T"/usr/share/{man,doc,info,gir-1.0}
	find "$T"/usr/share/locale -mindepth 1 -maxdepth 1 ! -name "en*" ! -name locale.alias -exec rm -rf {} +
}
