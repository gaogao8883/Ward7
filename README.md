# 第七病房 Ward7

手机/电脑 3D 恐怖游戏，HTML + Three.js 代码建模。废弃医院第一人称：病房层护士长追逐、药房密码与保险丝解密，B2 设备层合闸，B3 太平间旧址，后院守夜人追逐与大铁门三重锁。

当前版本：v1.1.8（安卓更新源已切 GitHub；最新 Release 为 v1.1.7）

## 仓库内容

- `index.html`：游戏本体（HTML + JavaScript + Three.js，约 1.7 万行）
- `assets/`：剧情图、海报、鬼脸图、图标（35 张）+ `three.min.js`
- `assets/version.json`：安卓更新清单（游戏优先查它的 raw 地址，`apkUrl` 指向 GitHub Release 的 APK）
- `BUILD-APK.md`：安卓打包说明（签名钥匙与密码未随源文件发布）
- `make-icon.py`：图标生成脚本

## 安卓版与自动更新

- 下载：[Releases](https://github.com/gaogao8883/Ward7/releases) 里的 `diqibingfang-vX.Y.Z.apk`，覆盖安装存档保留（同签名）。
- 游戏启动时检查更新：优先读 `https://raw.githubusercontent.com/gaogao8883/Ward7/main/assets/version.json`，旧地址兜底；发现新版弹窗自动下载安装。
- 发新版：打包新 APK → 发 Release（tag `vX.Y.Z`，附件 APK）→ 把 `assets/version.json` 的 `versionCode`/`versionName`/`apkUrl` 改成新版并提交。v1.1.8 及以后装机即可自动收到。

## 本地运行

用浏览器直接打开 `index.html` 即可玩（file:// 下下载按钮自动隐藏）；或起一个静态服务器：

```bash
python3 -m http.server
```

然后访问 `index.html`。改游戏直接改 `index.html`，刷新即可。剧情过场在 CUTSCENES，四层主线在 interactables / elevatorInteract，怪物 AI 在 updateMonster。

## 操作

- 电脑：点击后鼠标消失、移鼠标转视角，长按 Alt 显示鼠标，WASD 移动，E 交互（须正对物品），Shift 疾跑，空格跳跃，F 手电，C 蹲伏，Esc/P 菜单，被抓住时狂按 E 挣脱。
- 手机：横屏游玩，左摇杆移动，右半屏划屏转视角，右侧按钮交互/疾跑/蹲伏/手电/跳跃。
