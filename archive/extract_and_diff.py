import struct
import os
import difflib
from erofs_tool import ErofsReader, get_partitions, lz4_decompress_block

def read_erofs_file(reader, nid):
    ino = reader.read_inode(nid)
    dl = ino["datalayout"]
    if dl in (0, 2):
        return reader.read_uncompressed_data(ino)
    elif dl == 3:
        # EROFS_INODE_COMPRESSED_COMPACT
        # inline_off aligned to 8 bytes has 8-byte z_erofs_map_header
        pos = (ino["inline_off"] + 7) & ~7
        # Read compact indexes to find starting block
        hdr = reader.read_bytes(pos, 64)
        # First 8 bytes: map_header. Next is compact index pack.
        # In 4B compact pack (lobits=12 -> 0x00100120 or similar), blkaddr is at offset 8+4 = 12 (or 8+8=16)
        # Wait: let's inspect the compact index pack properly!
        # Let's parse compact index pack:
        pass
    return None

with open(r"1_stock20images/super.img", "rb") as f:
    parts = get_partitions(f)
    r_ven = ErofsReader(f, parts["vendor_a"])
    r_dlkm = ErofsReader(f, parts["vendor_dlkm_a"])

    # Let's find nid of modules.load in vendor_dlkm_a
    for path, nid, ftype in r_dlkm.walk():
        if path == "/lib/modules/modules.load":
            ino = r_dlkm.read_inode(nid)
            pos = (ino["inline_off"] + 7) & ~7
            hdr = r_dlkm.read_bytes(pos, 64)
            print("modules.load ino:", ino, "hdr:", hdr[:32].hex())

    for name, nid in [("build.prop", 82), ("vendor_file_contexts", None), ("vendor_sepolicy.cil", None)]:
        if nid is None:
            for path, n, ft in r_ven.walk():
                if path.endswith("/" + name):
                    nid = n
                    break
        ino = r_ven.read_inode(nid)
        pos = (ino["inline_off"] + 7) & ~7
        hdr = r_ven.read_bytes(pos, 64)
        print(name, "ino:", ino, "hdr:", hdr[:32].hex())
