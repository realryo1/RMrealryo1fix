import struct

path = r"1_stock20images/super.img"
offsets = {
    "odm_a": 1048576,
    "product_a": 307232768,
    "system_a": 2929721344,
    "system_dlkm_a": 8862564352,
    "system_ext_a": 8872001536,
    "vendor_a": 10000269312,
    "vendor_dlkm_a": 11322523648,
}

with open(path, "rb") as f:
    for name, off in offsets.items():
        f.seek(off + 1024)
        sb = f.read(128)
        erofs_magic = struct.unpack("<I", sb[:4])[0]
        ext4_magic = struct.unpack("<H", sb[0x38:0x3A])[0]
        print(f"{name:15s}: erofs_magic=0x{erofs_magic:08X} (is_erofs={erofs_magic==0xE0F5E1E2}), ext4_magic=0x{ext4_magic:04X}")
