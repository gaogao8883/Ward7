# 第七病房 Ward7

手机/电脑 3D 恐怖游戏，HTML + Three.js 代码建模。废弃医院第一人称：病房层护士长追逐、药房密码与保险丝解密，B2 设备层合闸，B3 太平间旧址，后院守夜人追逐与大铁门三重锁。

当前版本：v1.1.7

## 仓库内容

- `index.html`：游戏本体（HTML + JavaScript + Three.js，约 1.7 万行）
- `assets/three.min.js`：Three.js 库
- `assets/version.json`：版本与更新检查配置
- `BUILD-APK.md`：安卓打包说明（签名钥匙与密码未随源文件发布）
- `make-icon.py`：图标生成脚本

## 图片素材说明

剧情图、海报、鬼脸图和图标等二进制图片（`assets/*.webp`、`assets/*.png`，共 35 个）未随本仓库发布，完整图片在源文件 zip（Ward7-Source-v1.1.7.zip）和 APK 安装包里。把 zip 里的 `assets/` 图片补到本仓库 `assets/` 目录后，本地即可完整运行；不补图片时 3D 游戏本体仍可打开，但封面与剧情过场图会缺失。

缺失图片清单：

- `assets/app-icon.png`
- `assets/apple-touch-icon.png`
- `assets/cut-b2record.webp`
- `assets/cut-b3hall.webp`
- `assets/cut-boiler.webp`
- `assets/cut-cabin.webp`
- `assets/cut-chase.webp`
- `assets/cut-cold.webp`
- `assets/cut-corpse.webp`
- `assets/cut-count.webp`
- `assets/cut-dawn.webp`
- `assets/cut-dawn2.webp`
- `assets/cut-doorface.webp`
- `assets/cut-elevator.webp`
- `assets/cut-furnace.webp`
- `assets/cut-fuse.webp`
- `assets/cut-gateback.webp`
- `assets/cut-ghostface.webp`
- `assets/cut-ghostface2.webp`
- `assets/cut-graves.webp`
- `assets/cut-guide.webp`
- `assets/cut-nurse.webp`
- `assets/cut-outside.webp`
- `assets/cut-panel.webp`
- `assets/cut-record.webp`
- `assets/cut-roster.webp`
- `assets/cut-specimen.webp`
- `assets/cut-wake.webp`
- `assets/cut-warden.webp`
- `assets/cut-yard.webp`
- `assets/favicon.png`
- `assets/ghost-window-1.webp`
- `assets/ghost-window-2.webp`
- `assets/poster-land.webp`
- `assets/poster.webp`

## 本地运行

用浏览器直接打开 `index.html` 即可玩（file:// 下下载按钮自动隐藏）；或起一个静态服务器：

```bash
python3 -m http.server
```

然后访问 `index.html`。改游戏直接改 `index.html`，刷新即可。剧情过场在 CUTSCENES，四层主线在 interactables / elevatorInteract，怪物 AI 在 updateMonster。

## 操作

- 电脑：点击后鼠标消失、移鼠标转视角，长按 Alt 显示鼠标，WASD 移动，E 交互（须正对物品），Shift 疾跑，空格跳跃，F 手电，C 蹲伏，Esc/P 菜单，被抓住时狂按 E 挣脱。
- 手机：横屏游玩，左摇杆移动，右半屏划屏转视角，右侧按钮交互/疾跑/蹲伏/手电/跳跃。
