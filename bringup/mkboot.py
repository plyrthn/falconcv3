#!/usr/bin/env python3
"""Pack a boot image (header v2) the PICO Neo 3's ABL accepts: a raw Image, the dtb and a ramdisk.

    mkboot.py IMAGE DTB RAMDISK OUT [CMDLINE]

The load addresses and OS version are the ones the stock image carries.
"""
import hashlib
import struct
import sys

PAGE = 0x1000
KERNEL_ADDR, RAMDISK_ADDR, SECOND_ADDR, TAGS_ADDR = 0x8000, 0x1000000, 0xF00000, 0x100
DTB_ADDR = 0x1F00000
OS_VERSION = 0x14000154
CMDLINE = ("androidboot.hardware=qcom androidboot.console=ttyMSM0 swiotlb=2048 "
           "g_ether.idVendor=0x1d6b g_ether.idProduct=0x0150 "
           "reboot=panic_warm panic=0 loglevel=8 buildvariant=user")


def pad(b):
    return b + b"\0" * (-len(b) % PAGE)


def main(kernel, dtb, ramdisk, out, cmdline=CMDLINE):
    k, d, r = (open(p, "rb").read() for p in (kernel, dtb, ramdisk))
    cmd = cmdline.encode()
    if len(cmd) > 511:
        sys.exit("cmdline is over 511 bytes: the ABL passes only the header's first field")
    ids = hashlib.sha1(k + struct.pack("<I", len(k)) + r + struct.pack("<I", len(r))
                       + struct.pack("<II", 0, 0) + d + struct.pack("<I", len(d))).digest()
    hdr = struct.pack("<8s10I16s512s32s1024sIQI", b"ANDROID!", len(k), KERNEL_ADDR, len(r), RAMDISK_ADDR,
                      0, SECOND_ADDR, TAGS_ADDR, PAGE, 2, OS_VERSION, b"", cmd, ids.ljust(32, b"\0"),
                      b"", 0, 0, 1660)
    hdr += struct.pack("<IQ", len(d), DTB_ADDR)
    img = pad(hdr) + pad(k) + pad(r) + pad(d)
    open(out, "wb").write(img)
    print(len(img), hashlib.sha256(img).hexdigest())


if __name__ == "__main__":
    if len(sys.argv) < 5:
        sys.exit(__doc__)
    main(*sys.argv[1:])
