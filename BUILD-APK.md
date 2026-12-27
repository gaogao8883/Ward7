# 第七病房 APK 打包说明

- 当前版本：v1.1.7（versionCode 18），包名 `com.xiaogao.diqibingfang`，应用名「第七病房」
- 成品：`assets/diqibingfang.apk`；更新清单：`assets/version.json`（与网页 `<head>` 里 `<!--APK-UPDATE-MANIFEST {...}-->` 注释内容一致）
- 签名：`diqibingfang.keystore`（本目录，未对外发布），alias `diqibingfang`，store/key 密码均为 `（签名密码未随源文件发布）`（2026-12-27 找回并记录，勿再丢）。**以后所有版本必须用同一把钥匙签名，否则手机无法覆盖安装更新。**
- 安卓壳源码在 `~/apkbuild/app/`（MainActivity 全屏横屏 WebView 加载打包的 index.html+assets，离线可玩；启动时检查更新），构建脚本 `/tmp/build-apk.sh`（逻辑见下，丢了按此重建）。

## v1.1.7 变更（不追逐不震动 · 再稍微恐怖一点）
- 相机震动门控：只在怪物追逐、被抓挣脱或 jump scare 短脉冲时震动，非追逐去掉理智手抖/随机 sway/FOV 呼吸，探索画面稳；追逐越近抖得越明显。手机震动仍默认关。
- 恐怖小幅加压：余光人影/幻觉/小惊吓/停电略加密，雾略浓、恐惧暗角略深、怪物眼睛更亮、心跳更早；难度与怪物速度感知不变。

## v1.1.5 变更（总体全部再恐怖一点 · 不加震动）
- 用户原话「总体全部再恐怖一点」+「不要加震动了」+「已有的减轻就行」。四层（病房/B2/B3/后院）全生效，不靠提速/变难吓人：怪物速度、感知、抓取半径、挣脱难度数值未动。
- 环境：雾室内 0.071→0.089、后院 0.028→0.039（/WORLD_S），半球光 0.21→0.13、月光 0.15→0.09、天花板灯 3.6→2.6 且闪烁掉电更勤，暗角/恐惧遮罩加深，环境反射 0.32→0.19；噪点不增（不糊、不满屏白点），不重复图片、无配音。
- 手电：光束角 0.52→0.42、penumbra 0.6→0.45、中心更亮边缘更暗、补光减半；低电量阈值 28→36、怪物 10m 内闪烁更狠、平时随机微闪、指向抖动加大。
- 理智/幻觉：摸黑/追逐/躲藏掉理智加快、恢复放慢（被动下限 16 不变）；幻觉间隔约减半并新增贴耳数十九、双耳呼吸、刮墙/拖链、灭灯贴耳四类；心跳提前（理智<68）、呼吸声更早。
- 小 jump scare：micro 间隔病房 9–15→6.5–10.5 秒、其余层 6.5–11→5–8.5 秒，新增 12 个事件（贴耳数数、刮墙、手电连灭、脚步停在身后、呼叫铃、病床响、阀门自转、冰柜呼气、焚尸炉敲门、标本罐敲玻璃、围栏摇晃、墓碑点名）；余光人影、窗外鬼脸/过客、闪电鬼影、游荡鬼魂、血爪印（含新增后院 5 个点位：门卫室/发电机棚）、全黑停电全部加密；躲柜子里的小惊吓也加密。
- 护士长/守夜人压迫感：眼睛红光巡逻/追逐大幅提亮、头抽动更勤；搜索时数床号 4–7.5→2.8–5 秒、刮骨锯/拖链追逐+搜索都响、脚步/低吼更远更响；巡逻停步倾听更久并伴数数/钥匙声；悄悄靠近（stalk）34–52→24–38 秒、距离带不变（8.5–13m）、现身伴数数+刮铁+贴耳低语、停顿更久给玩家反应。
- 音乐：65bpm 拖慢、Fmaj7/Bbmaj7→Fm7/Bbm7、旋律改错音、琶音随机错音、音乐盒错音+三全音、静默小节 1→2 小节、静默里心跳更重、强度整体上移、duck 静默更深更久；封面曲放慢+偶发错音。
- 震动：新增设置「手机震动」默认关（旧存档不自动开、存档码导入同样默认关）；已有挣脱震动全部改走 buzz() 门控且图案减轻约一半（[70,40,110]→[35,30,55] 等），不新增任何震动点。
- 打包：同签名（证书 SHA-256 `081b1214…de316` 实测一致）、versionCode 16；version.json 重新上传，MainActivity 的 UPDATE_JSON_URL 已指向新链；封面下载按钮同步 v1.1.5。电脑版 `Ward7-Windows-v1.1.5.zip`（Ward7/Ward7.exe 英文名、resedit 图标+版本 1.1.5、README 中文 UTF-8），成品 `~/workspace/proactivity/Ward7-Windows-v1.1.5.zip`。
- 本版 APK 直链（48 小时，2026-12-29 17:53 前有效）：https://muse.ai/files/1478441122025658/2068476387150786/gkr2ilzr2cq8an3z4tk5oiq5/diqibingfang.apk
- 电脑版 zip 直链（48 小时，2026-12-29 17:54 前有效）：https://muse.ai/files/1478441122025658/1897733808021876/wvbazsqs8z0kyxm7tmtbz6fp/Ward7-Windows-v1.1.5.zip

## v1.1.4 变更（病人可重复抓手 + 电脑包英文名防乱码）
- 用户截图两条：①Windows zip 解压后文件夹/exe 中文名乱码（zip 文件名编码）；②床上病人只坐起来一次、坐起没抓手。
- 根因：坐起是 55% 概率掷骰 + 躺回冷却 24–38 秒；抓手半径 d2<1.7（距床中心 1.3m）比床边正常站位还小，坐着再调查只给凝视文案不抓。
- 修：每次调查必坐起（延迟 0.35–0.95 秒，grabPending 标记），坐起动画一结束立刻抓手进挣脱（电脑狂按 E/手机狂点「挣脱！」）；坐着时走近 2.5m 内或再调查直接被抓；躺回途中再调查立刻反身再坐起；冷却 24–38→4–7 秒且调查可越过。挣脱→躺回→再调查可无限重复。操作指南同步「每次都抓」。
- 电脑版改全英文文件名：`Ward7-Windows-v1.1.4.zip` → 文件夹 `Ward7/` + `Ward7.exe` + `resources.neu` + `README.txt`（内容中文 UTF-8），zip 内全部 ASCII 名，解压不再乱码；exe 图标仍红眼睛护士长+血红7（resedit 换图标、版本信息 1.1.4、OriginalFilename Ward7.exe），窗口标题/游戏内仍中文。成品 `~/workspace/proactivity/Ward7-Windows-v1.1.4.zip`；Neutralino 工程 `/tmp/ward-neu/wardapp`（binaryName 已改 Ward7，/tmp 只有 512M，打包 zip 阶段会 ENOSPC，产物在 dist/Ward7/ 手工组包到 workspace）。
- 同签名（证书 SHA-256 `081b1214…de316` 实测一致）、versionCode 15；version.json 重新上传，MainActivity 的 UPDATE_JSON_URL 已指向新链；封面下载按钮同步 v1.1.4（download 名改英文 DiQiBingFang-v1.1.4.apk / Ward7-Windows-v1.1.4.zip）。
- 本版 APK 直链（48 小时，2026-12-29 17:36 前有效）：https://muse.ai/files/1478441122025658/1508651327886329/3lxccjbum3nat1h18ap84mxw/diqibingfang.apk
- 电脑版 zip 直链（48 小时，2026-12-29 17:36 前有效）：https://muse.ai/files/1478441122025658/1056450360078917/nlke6r7nxw7dviwu6wwebj3t/Ward7-Windows-v1.1.4.zip

## v1.1.3 变更（鬼脸 + 清晰度 + 电脑版）
- 窗户鬼脸恢复必见（用户截图：字幕「又是那张脸」但玻璃上只有雨）：根因是贴脸只停 1.15 秒（字幕 4.6 秒）、且环境淡入/随机事件可把交互惊吓盖掉或提前隐藏。修：两张用户鬼图（ghost-window-1/2）穿插贴脸停留 2.4–2.6 秒、环境淡入 3.4 秒不透明度 0.66→0.9、随机贴脸 0.46→1.1 秒；每扇窗 faceToken 所有权（只有当前主人能隐藏）、face 平面放大 1.52×1.58→1.66×1.72、renderOrder 6 置于雨层之上、DoubleSide、frustumCulled=false、触发时强制 group 可见（距离剔除吃不掉）；鬼图改 512×512 POT 保 mipmap。手机流畅档同样生效。
- 手机清晰度再拉（0.92 仍马赛克）：流畅档像素比上限 0.92→1.12、下限 0.65→0.75；均衡 1.15→1.35/下限 0.95，精细手机 1.6（桌面 1.5 不变）；动态分辨率更保守——30 帧采样、>30ms 才降 0.06、>24.5ms 降 0.03、降后冷却 45 帧，恢复 <18.5ms/45 帧升 0.09；各向异性 4→8、纹理显式 LinearMipmapLinear/Linear 过滤，窗户天空/雨幕画布 256→512。Lambert/合并/剔除保帧率不变，真机帧率待用户实测（还卡可切流畅档已是最低，或报卡在哪层）。
- 电脑版 Windows（点开即玩、同款桌面图标）：Neutralinojs 6.11 轻量壳（Electron 包 108MB 超内置存储上限 413，弃用），`第七病房.exe`（2.6MB，PE 图标已换红眼睛护士长+血红7、版本信息 1.1.3）+ `resources.neu` + 使用说明，zip 9.7MB。解压双击 exe 即玩、不用安装；右键发送到桌面快捷方式即同款图标。存档经 WardNative 桥落 exe 同目录 `.storage`（关掉重开在、覆盖更新保留该文件夹）；F11 全屏。源码工程在 `/tmp/ward-neu/wardapp`（bootstrap 先读存档再载 game.html），成品 zip 在 `~/workspace/proactivity/第七病房-Windows版-v1.1.3.zip`；封面新增「电脑版 Windows」下载按钮（App 内自动隐藏）。
- 同签名（证书 SHA-256 `081b1214…de316` 实测一致）、versionCode 14；version.json 重新上传，MainActivity 的 UPDATE_JSON_URL 已指向新链；封面下载按钮同步 v1.1.3。
- 本版 APK 直链（48 小时，2026-12-29 17:17 前有效）：https://muse.ai/files/1478441122025658/1771186418009053/nfn91vjh2ooppmqqoi134ge1/diqibingfang.apk
- 电脑版 zip 直链（48 小时，2026-12-29 17:16 前有效）：https://muse.ai/files/1478441122025658/1504661881734447/ojc91yc22qoe8nip175ffzt4/____-Windows_-v1.1.3.zip

## v1.1.2 变更（手机端三修）
- 画面不再马赛克：手机流畅档像素比上限 0.62→0.92、下限 0.45→0.65，动态分辨率只在真卡时短暂下探；各向异性 2→4。Lambert 材质/合并几何/剔除等帧率优化保留，真机帧率待用户实测。
- 设置/操作指南菜单重排：紧凑头 + 中间滚动区占满剩余高度 + 底部按钮单行四列；横屏短高时隐藏提示行、设置双列。中间不再只剩一条缝、按钮不再盖住内容。
- 按钮放大且更灵：统一尺寸体系按屏幕短边 vmin 缩放（普通键 clamp 58–74px、交互 80–98px、系统键 45–56px、摇杆 124–152px）；蹲伏/手电改 pointerdown 触发，hold 键加 lostpointercapture/弹窗重置，修复偶发不灵与按住卡死。
- 同签名（证书 SHA-256 `081b1214…de316` 实测一致）、versionCode 13；包内 index.html 与打包时源码逐字节一致，含 0.92/菜单重排/按钮放大标记；version.json 重新上传，MainActivity 的 UPDATE_JSON_URL 已指向新链；封面下载按钮同步 v1.1.2。
- 本版 APK 直链（48 小时，2026-12-29 16:27 前有效）：https://muse.ai/files/1478441122025658/1891940558616886/05gtiydnagp7m0ztukeo6txe/diqibingfang.apk

## v1.1.1 变更（锦上添花 · 不涉及服务器/数据库）
- v1.1.1：修复导入存档码字段清洗（区域/难度白名单、数值强制转换、转义），审计 security high 两轮已修；版本号递增确保旧版更新检查优先拿到修复版清单。以下为本轮功能。
- 用户明确「不涉及服务器」：没有后端、没有数据库、没有云存档/联网榜/统计上报。存档、设置、排行榜、统计、反馈全部在本机。
- 手机原生持久化：MainActivity 新增 `WardNative` JS 桥（SharedPreferences `ward7`），游戏经 `WardStore` 落盘——检查点存档（进度/物品/难度/用时/被抓，自动保存+继续夜班）、设置（难度/灵敏度/音量/亮度/画质/字幕/静音）、本机夜班排行榜（通关用时/评级/被抓，前十）、本机统计（卡关目标停留≥3分钟/帧率采样/报错，可关可清）、反馈（分类保存+复制/分享反馈包）。关掉重开、覆盖更新都保留；退出确认文案已改「进度已保存在手机里」。
- 网页版无账号后端、不落盘（平台限制）：数据只在本次打开期间，靠菜单「存档码」导入导出迁移到手机/别的浏览器；封面与菜单均已明说，不冒充云端。导入存档码做数值清洗+转义（防恶意存档码注入，审计 high 已修）。
- 更新：菜单新增「检查更新」手动触发（原生桥 checkUpdate，无更新/失败都有提示，失败不卡游戏）；下载失败改弹窗说明直链 48 小时过期。长期托管仍未接（需用户长期公开地址），version.json/APK 直链仍 48 小时，分享页清单兜底发现新版不变。
- 同签名（证书 SHA-256 `081b1214…de316` 实测与 v1.0.9 一致）、versionCode 12；version.json 重新上传，MainActivity 的 UPDATE_JSON_URL 已指向新链；封面下载按钮同步 v1.1.1。探针实测：排行榜弹窗、反馈保存、存档码导出、开始→回标题出现「继续夜班」→继续进入 HUD 均正常、无控制台报错（网页内存后端；手机原生落盘与真机帧率未实测）。
- 本版 APK 直链（48 小时，2026-12-29 16:13 前有效）：https://muse.ai/files/1478441122025658/1560603986125105/pzg5qdg86ee9bn7iejvrk3mq/diqibingfang.apk

## v1.0.9 变更
- 紧急修复 v1.0.8 手机优化误伤桌面版：`StdMat(o)` 非触屏分支误写 `return new StdMat(o)` 无限递归，桌面报错 Maximum call stack size exceeded、开始按钮卡在「正在打开病房门…」。改为 `return new THREE.MeshStandardMaterial(o)`；触屏 Lambert 分支与全部手机优化数值（像素比上限 0.62、光源 7、粒子/草丛减量等）原样保留。
- 复测：探针桌面视口点「开始夜班」正常进入过场、无控制台报错（桌面 3D 实景在审计软件渲染下超时，未实测帧率）；手机视口开始→跳过正常进入 3D 实景、无报错，Lambert 流畅档不变。真机帧率仍需用户实机确认。
- 同签名（证书 SHA-256 `081b1214…de316` 实测与 v1.0.8 一致）、versionCode 10；包内 index.html 已核实含修复行与 v10 更新清单注释；version.json 重新上传，MainActivity 的 UPDATE_JSON_URL 已指向新链；封面下载按钮文件名同步 v1.0.9。
- 本版 APK 直链（48 小时，2026-12-29 15:54 前有效）：https://muse.ai/files/1478441122025658/2302147423690003/l5sq7v582gve45f6z04sm64j/diqibingfang.apk

## v1.0.8 变更
- 手机帧率大优化（用户实机仍卡）：触屏设备全部材质 MeshStandard→MeshLambert（StdMat 工厂，桌面不变），关法线贴图/环境 IBL、各向异性 8→2；流畅档光源 9→7（关月光方向光+手电补光点光源）；像素比上限 0.7→0.62、下限 0.55→0.45，动态分辨率 15 帧判定快速降（>24ms 降 0.12）、240 帧干净才慢升 0.04；合并静态 chunk + 窗户远距剔除（室内 19.5m/后院 25m，5Hz 检查）；粒子约减半（灰尘 420→180 等）、草丛卡 3→2 面且密度降、窗户云层/月光光束触屏关、球体/圆角盒分段降；呼吸/闪烁/物品光圈/窗户贴图半频、护士长/守夜人非追逐半频、HUD 200ms 节流、噪点基础 0.05→0.035。
- 量测（手机模拟探针同位置，软件渲染只比计数不比帧率）：出生点 draw calls 56→54、三角形 45126→26282、可见网格 784→710、透明可见 117→96、Standard 可见 702→0（Lambert 652）、光源 9→7、纹理 43→26、shader 程序 56→46；菜单预热 B2 渲染 calls 270→257、三角形 244110→191854。阴影/抗锯齿手机本就关，保持关。真机帧率未测，需用户实机确认。
- 同签名（证书 SHA-256 `081b1214…de316` 实测一致）、versionCode 9；version.json 重新上传，MainActivity 的 UPDATE_JSON_URL 已指向新链；封面下载按钮文件名同步 v1.0.8。
- 本版 APK 直链（48 小时，2026-12-29 15:44 前有效）：https://muse.ai/files/1478441122025658/2259684757983647/a9sftd5eok3ejyf6bw7eav69/diqibingfang.apk

## v1.0.7 变更
- 图标推翻重做（用户否掉 v1.0.6 手绘版，嫌不恐怖）：AI 生成图（原图 `~/workspace/proactivity/media-generation-diqibingfang-icon-0-31ad11ef-f7eb-4dea-9de4-868c2d5cfe28.webp`）——暗绿废弃医院走廊、长发护士长剪影红眼睛站在门前、门上血红大「7」、头顶裂纹日光灯。裁掉原图黑边后生成 `assets/app-icon.png` 1024、favicon 192、apple-touch 180、根目录 `icon.webp` 256、APK 各密度 mipmap（48–192）+ adaptive 前景 432 全幅（护士居中、红 7 在圆形遮罩安全区内）；小尺寸预览红眼睛与红 7 仍可辨。玩法不变。
- 同签名（证书 SHA-256 `081b1214…de316`）、versionCode 8；version.json 重新上传，MainActivity 的 UPDATE_JSON_URL 已指向新链；封面下载按钮文件名同步 v1.0.7。
- 本版 APK 直链（48 小时，2026-12-29 15:06 前有效）：https://muse.ai/files/1478441122025658/1615550280600905/2hh2b7cwb71oqvt4h1838656/diqibingfang.apk

## v1.0.6 变更
- 新图标（手绘生成，脚本 `make-icon.py`，原图 `assets/app-icon.png` 1024px）：暗绿走廊尽头 7 号病房门、门窗后护士长剪影（护士帽红十字）、门上血红滴血大「7」、左墙红十字牌、头顶惨白日光灯。APK 各密度 mipmap（48–192）+ adaptive icon（`mipmap-anydpi-v26/ic_launcher(.xml)`/`ic_launcher_round`，前景 `drawable-nodpi/ic_launcher_foreground.png` 78% 安全区、背景色 `#04100B`）；网页 favicon/apple-touch-icon/og:image 同步换新（`assets/favicon.png`、`assets/apple-touch-icon.png`）。玩法不变。
- 更新清单 version.json 重新上传（48 小时链，2026-12-29 到期），MainActivity 的 UPDATE_JSON_URL 已指向新链；同签名（证书 SHA-256 与 v1.0.5 实测一致）、versionCode 7。构建脚本 `/tmp/build-apk.sh` 已按本文逻辑重建。
- 本版 APK 直链（48 小时，2026-12-29 14:57 前有效）：https://muse.ai/files/1478441122025658/1214866111231736/61eykd0xgz2zkhbq6stdqpoj/diqibingfang.apk

## v1.0.5 变更
- 床上病人坐起动画一结束、玩家在手边范围内就立刻抓住手腕进入挣脱小游戏，取消坐起后近身停留 1.1 秒才触发；她坐着时走进手边同样立刻被抓。电脑狂按 E、手机狂点中央「挣脱！」不变，操作指南同步改「一坐起来就会立刻抓住」。
- 更新清单 version.json 重新上传（48 小时链，2026-12-29 到期），MainActivity 的 UPDATE_JSON_URL 已指向新链；apkUrl/fallbackUrl 仍为分享副本地址，分享同步后旧版靠分享页清单发现 v6 并下载覆盖。同签名（证书与 v1.0.4 实测一致）、versionCode 6。
- 本版 APK 直链（48 小时，2026-12-29 14:18 前有效）：https://muse.ai/files/1478441122025658/1923976611960973/qh5a6uvk0x5v88b252rawzht/diqibingfang.apk

## v1.0.4 变更
- 床上病人坐起抓住手腕新增挣脱小游戏：电脑狂按 E、手机狂点中央红色「挣脱！」大按钮（交互键也计数），挣脱进度条+抓握强度、手指压腕带视觉、镜头抖动/音效/震动；太慢抓更紧、拖向床边、理智大掉，三次抓紧后她自行松手（不死、不软锁），难度随简单/普通/噩梦缩放；挣开后躺回、冷却 24–38 秒。操作指南/封面提示同步。
- 更新清单 version.json 重新上传（48 小时链，2026-12-29 到期），MainActivity 的 UPDATE_JSON_URL 已指向新链；apkUrl/fallbackUrl 仍为分享副本地址，分享同步后旧版靠分享页清单发现 v5 并下载覆盖。同签名、versionCode 5。
- 本版 APK 直链（48 小时，2026-12-29 前有效）：https://muse.ai/files/1478441122025658/1727151255867321/bgm2gshz1c5jcdkdwcmx6uzl/diqibingfang.apk

## v1.0.3 变更
- 噪点大幅减弱（基础 0.2→0.05、低理智上限 0.54→0.12）、暗角/压迫暗角收轻；桌面动态分辨率下限 0.5→0.9、高画质上限 1.5，画面不再糊。
- canvas 显示尺寸改由 CSS 恒定铺满 stage（JS 只改绘制 buffer，不再写像素宽高），加 500ms 自愈检查 + pointerlock/fullscreen 事件重算，根治画面缩左上角。
- 后院草丛重做：512 细长弯曲草叶卡（深绿→苔绿/枯黄渐变、三色调变体、三层密度、3 面交叉），地面草皮压暗，栀子灌木与树篱顶改叶卡、去掉绿色椭圆体；全部静态合并，绘制调用不增。
- 更新清单 apkUrl/fallbackUrl 仍为分享副本地址，分享链接同步后旧版靠分享页清单发现 v4 并下载覆盖。

## v1.0.2 变更
- 横屏全屏封面（新增 `assets/poster-land.webp`，打包时一并拷入）；修复动态分辨率下 canvas 缩到左上角；右侧按钮重排；菜单加 ✕/点遮罩/安卓返回键关闭（MainActivity 调 `window.__wardBack()`）；手机默认流畅画质（像素比 0.7、无阴影、少光源）。
- 更新检查改为两路都查、取 versionCode 较大者，旧的托管 version.json 不再遮挡分享页清单。
- 本版 `apkUrl` 与 `fallbackUrl` 均为分享副本地址；分享链接同步后，旧版靠分享页清单发现新版（旧托管 version.json 链接过期前，旧版可能先读到旧清单，需手动下载覆盖安装一次）。

## 更新检查（v1.0.1 修复）
旧版查分享链接下 `assets/version.json`，实测 HTTP 403，更新永远触发不了。现改为双路，任一成功即可：
1. 公网免登录的 `version.json`（Muse 内置存储 `remote-storage upload-file`，链接 48 小时过期）——APK 内 `UPDATE_JSON_URL`。
2. 兜底：抓分享页 HTML，解析内嵌 `APK-UPDATE-MANIFEST` 注释——地址长期不变，存储链接过期后靠它发现新版。
清单 `apkUrl` 是公网 APK 直链，下载失败自动试 `fallbackUrl`（分享副本）。发现 versionCode 更大 → 弹窗 → 下载 → 弹安装。

⚠️ 内置存储链接 48 小时过期：过期后弹窗仍会出现（靠兜底清单），但 `apkUrl` 下载会失败，直到重新上传 APK 并更新清单+同步分享。**要长期省事，需把 version.json/APK 放到用户自己的长期公网托管（如连接 GitHub 公开仓库或 Google Drive 公开链接），再把 `UPDATE_JSON_URL` 改指那里。**

## 发新版流程
1. 游戏改完后，把新 `index.html` 和 `assets/*.webp`、`assets/three.min.js` 拷进 `~/apkbuild/app/assets/`（index.html 放根，图片放 `assets/assets/`）。
2. `~/apkbuild/app/AndroidManifest.xml` 里 versionCode +1、versionName 改新版。
3. 先构建一版 APK 上传（`remote-storage upload-file`）拿 `apkUrl`，写 `assets/version.json`（versionCode/versionName/apkUrl/fallbackUrl/notes）并上传拿 `version.json` 链接，把链接填进 MainActivity 的 `UPDATE_JSON_URL` 后重新构建最终 APK，再上传最终 APK 拿下载链接。
4. `index.html` 的 `APK-UPDATE-MANIFEST` 注释与封面下载按钮 href 改成最终 APK 链接、版本号同步；最终 APK 覆盖 `assets/diqibingfang.apk`。
5. 同步分享链接——已装 APK 靠分享页清单发现新版，没同步就看不到。
构建：aapt2 compile/link、javac（-encoding UTF-8 --release 8 -cp android.jar）、d8、zipalign、apksigner（同一 keystore）；工具在 `~/apkbuild/sdk/build-tools/34.0.0`，JDK 在 `~/apkbuild/jdk`。
