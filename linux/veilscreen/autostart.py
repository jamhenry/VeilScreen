"""XDG 自启动管理（~/.config/autostart/veilscreen.desktop）。"""

import shutil

from .config import AUTOSTART_PATH

_DESKTOP = """[Desktop Entry]
Type=Application
Name=VeilScreen 隐幕
Comment=远程控制时遮盖本地屏幕防窥
Exec={exe} --minimized
Icon=veilscreen
Terminal=false
X-GNOME-Autostart-enabled=true
"""


def set_autostart(enabled, exe=None):
    if not enabled:
        try:
            AUTOSTART_PATH.unlink()
        except FileNotFoundError:
            pass
        except OSError:
            return False
        return True
    exe = exe or default_exe()
    try:
        AUTOSTART_PATH.parent.mkdir(parents=True, exist_ok=True)
        AUTOSTART_PATH.write_text(
            _DESKTOP.format(exe=exe), encoding="utf-8"
        )
        return True
    except OSError:
        return False


def default_exe():
    return shutil.which("veilscreen") or "veilscreen"
