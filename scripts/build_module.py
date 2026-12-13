"""module/ から KernelSU 用 ZIP を作る。

出力: dist/RM_EvoX_realryo1Module_<version>.zip（version は module.prop の値、YYMMDD）
テキストは LF にそろえ、.sh には実行権限を付け、時刻を固定して、同じ中身なら同じ ZIP になるようにする。
"""
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MOD = ROOT / "module"
DIST = ROOT / "dist"
FILES = [
    "module.prop",
    "post-fs-data.sh",
    "service.sh",
    "uninstall.sh",
    "audio.sh",
    "frontcam.sh",
]


def read_prop(path: Path) -> dict:
    props = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if "=" in line and not line.startswith("#"):
            k, v = line.split("=", 1)
            props[k.strip()] = v.strip()
    return props


def main() -> int:
    props = read_prop(MOD / "module.prop")
    version = props["version"]
    if not (len(version) == 6 and version.isdigit()):
        print(f"version must be YYMMDD, got {version!r}", file=sys.stderr)
        return 1
    if props.get("versionCode") != version:
        print("versionCode must equal version", file=sys.stderr)
        return 1

    extra = sorted(p.name for p in MOD.iterdir() if p.is_file() and p.name not in FILES)
    if extra:
        print(f"files in module/ not listed in FILES: {extra}", file=sys.stderr)
        return 1

    DIST.mkdir(exist_ok=True)
    out = DIST / f"RM_EvoX_realryo1Module_{version}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        for name in FILES:
            data = (MOD / name).read_bytes().replace(b"\r\n", b"\n")
            info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3  # Unix
            mode = 0o755 if name.endswith(".sh") else 0o644
            info.external_attr = (0o100000 | mode) << 16
            zf.writestr(info, data)
    print(out)
    gh_out = __import__("os").environ.get("GITHUB_OUTPUT")
    if gh_out:
        with open(gh_out, "a", encoding="utf-8") as f:
            f.write(f"zip={out}\nversion={version}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
