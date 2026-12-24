# -*- coding: utf-8 -*-
"""把记账界面打包成单文件 exe（PyInstaller onefile + WebView2）。"""

import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
APP_NAME = "账本"
HTML_SRC = os.path.join(ROOT, "记账本.html")
HTML_DST = os.path.join(ROOT, "app.html")
ICON = os.path.join(ROOT, "app.ico")


def main():
    if not os.path.exists(HTML_SRC):
        sys.exit("找不到 记账本.html")
    shutil.copyfile(HTML_SRC, HTML_DST)

    dist_dir = os.path.join(ROOT, "dist")
    build_dir = os.path.join(ROOT, "build")

    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--noconfirm", "--clean", "--onefile", "--windowed",
        "--name", APP_NAME,
        "--add-data", "app.html;.",
        "--distpath", dist_dir,
        "--workpath", build_dir,
        "--specpath", ROOT,
    ]
    if os.path.exists(ICON):
        cmd += ["--icon", ICON]
    cmd.append(os.path.join(ROOT, "launcher.py"))

    print("开始打包：", " ".join(cmd[:6]), "...")
    subprocess.run(cmd, check=True, cwd=ROOT)

    shutil.rmtree(build_dir, ignore_errors=True)
    shutil.rmtree(os.path.join(ROOT, "__pycache__"), ignore_errors=True)
    for leftover in ("app.html", APP_NAME + ".spec"):
        path = os.path.join(ROOT, leftover)
        if os.path.exists(path):
            os.remove(path)

    exe_path = os.path.join(dist_dir, APP_NAME + ".exe")
    if os.path.exists(exe_path):
        size_mb = os.path.getsize(exe_path) / 1024 / 1024
        print("打包完成：%s（%.1f MB）" % (exe_path, size_mb))
    else:
        print("打包结束，但未找到 exe，请检查上面的输出。")


if __name__ == "__main__":
    main()
