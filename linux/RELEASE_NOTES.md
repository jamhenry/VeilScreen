# VeilScreen 隐幕 — Linux 实验版 0.6.0

远程控制时隐藏本地屏幕的隐私工具，**仅支持 X11 会话**。

## 0.6.0 变更（与 Windows 2.2.0 对齐）

- **项目更名**：MagicScreen 魔屏 → **VeilScreen 隐幕**
  - 命令与包名改为 `veilscreen`（desktop / 图标 / 自启动项同步改名）
  - 配置目录改为 `~/.config/veilscreen/`：旧 `~/.config/magicscreen/` 不会自动迁移，
    可手动把 `magicscreen.ini` 复制为 `veilscreen.ini`
  - 环境变量 `MAGICSCREEN_CONFIG_DIR` 改为 `VEILSCREEN_CONFIG_DIR`
  - 安装包文件名改为 `veilscreen_0.6.0_all.deb` / `veilscreen-0.6.0-linux-all.tar.gz`
- **托盘"防护方案"快捷切换**：断开物理屏 / 遮罩层一键切换，防护中切换自动重启防护
- **"遮罩场景"联动方案**：选择任一遮罩场景会自动切到遮罩层方案，
  避免停在断开物理屏上“选了却看不到”

## 0.5.0 变更（与 Windows 2.1.0 对齐）

- **遮罩场景预设**：遮罩样式新增第三种"场景预设"，内置 4 套"实时文字 + 底图"场景，
  文字由程序每秒重绘（4K 下依旧清晰）：
  - **暂时离开**："预计 HH:MM 回来 · 还有 N 分 N 秒"倒计时（按秒跳动），
    时长从托盘"遮罩场景 → 暂时离开"选择（15 / 30 / 60 分钟或自定义 5-720）
  - **远程协作中**：蓝色会话指示点 + 提示文字
  - **本地任务运行中，请勿关机或断电**："已运行 N 分 N 秒"（按秒跳动）
  - **待机中**：夜色城市底图 + 小标题 + 大号实时时钟 + 日期
- **托盘"遮罩场景"菜单**：随时切换场景，防护中即时生效
- **设置窗**：遮罩样式三选一（纯色 / 场景预设 / 自定义图片）；场景芯片整行居中；
  内嵌预览放大到 196×110，选场景即时预览
- 新增配置键 `OverlayMode=2`（场景预设）、`OverlayPreset`、`AwayMinutes`；
  旧配置中的 `idle`（待机钟面）自动并入 `standby`（待机中）
- 场景底图（无文字 JPEG）随包分发，文字在运行时绘制

## 功能

- **虚拟屏 + 双防护方案**：VKMS/dummy 虚拟输出作为远程画面主屏；
  物理屏可完全断开（无信号），或扩展后由纯色/场景/图片遮罩完整盖住
- **解锁**：连按解锁键 N 次（默认 `Z` × 5）或备用热键（默认 `Ctrl+Alt+Shift+F12`）立即解除；
  防护期间解锁键被全局拦截，不会输入到远控画面
- GTK 设置窗 + 托盘、开机自启、崩溃后布局自动恢复
- 配置文件与 Windows 版 `VeilScreen.ini` 键名兼容（`~/.config/veilscreen/`）

## 安装

依赖（Debian/Ubuntu 系）：

```bash
sudo apt install python3-gi gir1.2-gtk-3.0 python3-xlib x11-xserver-utils
sudo apt install gir1.2-ayatanaappindicator3-0.1   # 可选：托盘
```

deb 安装：

```bash
sudo dpkg -i veilscreen_0.6.0_all.deb
sudo apt -f install
```

tar.gz：解压到 `/` 即安装（`sudo tar -xzf veilscreen-0.6.0-linux-all.tar.gz -C /`），
或使用仓库内 `linux/setup/install.sh` 脚本。

## 已知限制

- 仅 X11；Wayland（含 XWayland）会话会拒绝运行
- 遮罩层需要图形界面会话；命令行开启时无法显示遮罩（状态栏会提示）
- 虚拟输出（VKMS/dummy）为必需项，部分发行版/显卡不可用
- 本版本由 CI 构建与静态验证；实机显示行为请先运行
  `veilscreen --selftest`，再用界面里的“测试 15 秒”验证
