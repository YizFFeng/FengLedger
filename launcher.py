# -*- coding: utf-8 -*-
"""账本 · 桌面版启动器

用 WebView2 承载内嵌的记账界面，数据以 JSON 文件形式保存在 exe 同目录，
便于直接复制、迁移和备份。
"""

import os
import sys
import tempfile
import time

try:
    import webview
except ImportError:
    webview = None

APP_TITLE = "账本"
DATA_NAME = "账本数据.json"
HTML_NAME = "app.html"


def base_dir():
    """exe 所在目录（打包后）或脚本所在目录（源码运行时）。"""
    if getattr(sys, "frozen", False):
        return os.path.dirname(os.path.abspath(sys.executable))
    return os.path.dirname(os.path.abspath(__file__))


def resource_path(name):
    """PyInstaller onefile 会把资源解压到 _MEIPASS。"""
    bundle = getattr(sys, "_MEIPASS", None)
    if bundle:
        return os.path.join(bundle, name)
    return os.path.join(base_dir(), name)


def _writable(directory):
    try:
        probe = os.path.join(directory, ".write_probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
        return True
    except OSError:
        return False


def resolve_data_path():
    """优先放在 exe 同目录（绿色版），不可写时退回用户目录。"""
    base = base_dir()
    preferred = os.path.join(base, DATA_NAME)
    if os.path.exists(preferred) or _writable(base):
        return preferred

    fallback_dir = os.path.join(
        os.environ.get("APPDATA") or os.path.expanduser("~"), "账本"
    )
    os.makedirs(fallback_dir, exist_ok=True)
    return os.path.join(fallback_dir, "ledger.json")


class Api:
    """暴露给前端 JS 的三个方法：load / save / reveal。"""

    def __init__(self, data_path):
        self.data_path = data_path

    def load(self):
        try:
            with open(self.data_path, "r", encoding="utf-8") as fh:
                return fh.read()
        except (OSError, ValueError):
            return None

    def save(self, payload):
        """原子写入：先写临时文件再替换，避免中途断电导致文件损坏。"""
        directory = os.path.dirname(self.data_path) or "."
        tmp_path = None
        try:
            fd, tmp_path = tempfile.mkstemp(dir=directory, suffix=".tmp")
            with os.fdopen(fd, "w", encoding="utf-8") as fh:
                fh.write(payload)
                fh.flush()
                os.fsync(fh.fileno())
            os.replace(tmp_path, self.data_path)
            return True
        except OSError:
            if tmp_path and os.path.exists(tmp_path):
                try:
                    os.remove(tmp_path)
                except OSError:
                    pass
            return False

    def reveal(self):
        try:
            folder = os.path.dirname(self.data_path) or "."
            if hasattr(os, "startfile"):
                os.startfile(folder)
                return True
        except Exception:
            pass
        return False

    def backup_corrupt(self, payload):
        """数据文件无法解析时，把原文另存一份，避免被空数据覆盖。"""
        try:
            with open(self.data_path + ".corrupt", "w", encoding="utf-8") as fh:
                fh.write(payload)
            return True
        except OSError:
            return False


def show_error(message):
    try:
        import ctypes

        ctypes.windll.user32.MessageBoxW(0, message, APP_TITLE, 0x10)
    except Exception:
        sys.stderr.write(message + "\n")


def selftest_worker(window):
    """以 LEDGER_SELFTEST=1 启动时执行：检查渲染结果并落盘，用于打包后验证。"""
    time.sleep(4.5)
    lines = []
    data_path = getattr(window, "_data_path", "")

    try:
        raw = window.evaluate_js(
            "JSON.stringify({"
            "bridge: !!(window.pywebview && window.pywebview.api),"
            "mode: (typeof Store !== 'undefined' ? Store.mode : 'no-store'),"
            "stats: document.querySelectorAll('.stat-value').length,"
            "nav: document.querySelectorAll('.nav-item').length,"
            "fab: !!document.querySelector('.fab'),"
            "loading: !!document.querySelector('.boot-loading'),"
            "title: document.title"
            "})"
        )
        lines.append("JS=" + str(raw))
    except Exception as exc:
        lines.append("JS_ERROR=" + repr(exc))

    # 验证「JS → Python 桥 → 文件」这条写入链路；先备份，测完还原
    backup = None
    had_file = False
    try:
        if data_path and os.path.exists(data_path):
            had_file = True
            with open(data_path, "r", encoding="utf-8") as fh:
                backup = fh.read()
    except OSError:
        pass

    try:
        window.evaluate_js('window.pywebview.api.save(\'{"selftest":true}\')')
        time.sleep(1.5)
        exists = bool(data_path) and os.path.exists(data_path)
        content = ""
        if exists:
            with open(data_path, "r", encoding="utf-8") as fh:
                content = fh.read()
        lines.append("WRITE_OK=" + str(exists))
        lines.append("WRITE_CONTENT=" + content[:60])
    except Exception as exc:
        lines.append("WRITE_ERROR=" + repr(exc))

    try:
        if had_file and backup is not None:
            with open(data_path, "w", encoding="utf-8") as fh:
                fh.write(backup)
        elif (not had_file) and data_path and os.path.exists(data_path):
            os.remove(data_path)
    except OSError:
        pass

    lines.append("DATA_PATH=" + data_path)
    lines.append("MEIPASS=" + str(getattr(sys, "_MEIPASS", "")))
    lines.append("FROZEN=" + str(getattr(sys, "frozen", False)))

    log_path = os.path.join(base_dir(), "_selftest.log")
    try:
        with open(log_path, "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines))
    except OSError:
        pass
    try:
        window.destroy()
    except Exception:
        pass


def main():
    if webview is None:
        show_error(
            "缺少运行库 pywebview，无法启动。\n"
            "请确认使用的是打包后的 账本.exe，而不是直接运行源码。"
        )
        return

    html_path = resource_path(HTML_NAME)
    if not os.path.exists(html_path):
        show_error("找不到界面文件 app.html，程序包可能不完整。")
        return

    data_path = resolve_data_path()
    selftest = bool(os.environ.get("LEDGER_SELFTEST"))

    try:
        window = webview.create_window(
            APP_TITLE,
            html_path,
            js_api=Api(data_path),
            width=1280,
            height=860,
            min_size=(980, 680),
            text_select=True,
        )
        window._data_path = data_path
        if selftest:
            webview.start(selftest_worker, window)
        else:
            webview.start()
    except Exception as exc:  # 多为 WebView2 运行时缺失
        show_error(
            "启动失败：%s\n\n"
            "如果提示与 WebView2 有关，请安装 Microsoft Edge WebView2 Runtime 后重试。\n"
            "下载地址：https://developer.microsoft.com/microsoft-edge/webview2/" % exc
        )


if __name__ == "__main__":
    main()
