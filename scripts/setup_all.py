#!/usr/bin/env python3
"""
一键准备脚本：
1. 下载 Three.js r128 到本地 libs/three.min.js
2. 生成四台仪器全部 44 条中文教学配音 MP3 到 audio/<仪器>/sXX.mp3
使用方法：python scripts/setup_all.py
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(cmd):
    print("\n>>> 执行:", " ".join(cmd))
    res = subprocess.run(cmd, cwd=ROOT)
    if res.returncode != 0:
        sys.exit(res.returncode)


def main():
    run([sys.executable, "scripts/fetch_threejs.py"])
    run([sys.executable, "scripts/generate_all_audio.py"])
    print("\n========================================================")
    print("资源准备完成！请运行：python -m http.server 8000 本地验收，")
    print("验收通过后即可推送 GitHub 并部署至 EdgeOne Pages / GitHub Pages。")
    print("========================================================")


if __name__ == "__main__":
    main()
