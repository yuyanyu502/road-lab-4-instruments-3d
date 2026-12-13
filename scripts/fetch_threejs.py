#!/usr/bin/env python3
"""
将 Three.js (r128) 下载到本地 libs/three.min.js
避免学生微信扫码时因海外 CDN 波动导致 3D 舞台白屏。
使用方法：python scripts/fetch_threejs.py
"""
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "libs" / "three.min.js"

MIRRORS = [
    "https://cdn.staticfile.net/three.js/r128/three.min.js",
    "https://cdn.bootcdn.net/ajax/libs/three.js/r128/three.min.js",
    "https://cdn.jsdelivr.net/npm/three@0.128.0/build/three.min.js",
    "https://unpkg.com/three@0.128.0/build/three.min.js",
]


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    if OUT.exists() and OUT.stat().st_size > 400_000:
        print(f"[跳过] {OUT.relative_to(ROOT)} 已存在 ({OUT.stat().st_size // 1024} KB)")
        return

    for url in MIRRORS:
        print(f"[尝试下载] {url}")
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=25) as resp:
                data = resp.read()
            if len(data) > 400_000 and b"THREE" in data[:20000]:
                OUT.write_bytes(data)
                print(f"[完成] 已保存至 {OUT.relative_to(ROOT)} ({len(data) // 1024} KB)")
                return
            print("  内容校验未通过，尝试下一个镜像...")
        except Exception as exc:
            print(f"  下载失败: {exc}")

    print("[错误] 所有镜像均下载失败，请检查网络连接后重试。")
    sys.exit(1)


if __name__ == "__main__":
    main()
