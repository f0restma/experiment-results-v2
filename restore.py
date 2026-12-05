"""下载 Release 中两个分卷，放在本脚本旁，运行 python restore.py。"""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent
manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
target = root / manifest["original_name"]
if target.exists():
    raise SystemExit(f"目标文件已存在，未覆盖：{target}")
for part in manifest["parts"]:
    p = root / part["name"]
    if not p.is_file() or p.stat().st_size != part["size"]:
        raise SystemExit(f"分卷缺失或大小不符：{p}")
whole = hashlib.sha256()
with target.open("xb") as out:
    for part in manifest["parts"]:
        digest = hashlib.sha256()
        with (root / part["name"]).open("rb") as src:
            while block := src.read(8 * 1024 * 1024):
                out.write(block)
                digest.update(block)
                whole.update(block)
        if digest.hexdigest() != part["sha256"]:
            raise SystemExit(f"分卷校验失败：{part['name']}；请删除不完整的目标文件后重新下载。")
if target.stat().st_size != manifest["original_size"] or whole.hexdigest() != manifest["original_sha256"]:
    raise SystemExit("完整文件校验失败。")
print(f"已还原并通过 SHA-256 校验：{target}")
