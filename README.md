# BlockSpaceProgram 整合包

BlockSpaceProgram 是一个受《坎巴拉太空计划》启发的 Minecraft 整合包，基于 Minecraft 1.21.1 和 NeoForge。玩家用船体方块和模板零件组装飞船，也可在装配台直接编辑船体、覆盖和拼接蓝图，并在天体附近的飞行模拟与轨道传播之间切换。工业、物理、任务和地形优先采用现有模组，现有模组覆盖不到的部分由自制模组补齐。 [项目路线图](https://github.com/jxt159753/BlockSpaceProgram/issues/24) · [自制模组仓库](https://github.com/jxt159753/BlockSpaceProgram)

本仓库用 packwiz 维护整合包清单和配置。0.2.0 alpha 是面向小范围测试者的沙盒内测版，沿用自制模组的原版材料配方，并加入母星环绕。任务和科技树由后续版本加入。 [母星环绕 #2](https://github.com/jxt159753/BlockSpaceProgram-Modpack/issues/2) · [生涯模式 #3](https://github.com/jxt159753/BlockSpaceProgram-Modpack/issues/3)

## 仓库内容

| 路径 | 内容 |
| --- | --- |
| `pack.toml` | 整合包版本，以及 Minecraft 和 NeoForge 的版本 |
| `index.toml` | 整合包内每个文件的路径和 SHA-256，由 `packwiz refresh` 生成 |
| `mods/*.pw.toml` | 每个模组一个元数据文件，记录下载地址、哈希和运行端 |
| `server.properties` | 专用服新建存档时使用的世界预设 |
| `scripts/sync_prism.py` | 从 Prism 实例同步模组和配置，或更新自制模组版本 |
| `AGENTS.md`、`CLAUDE.md` | 参与开发的要求 |

`.mrpack` 记录 Modrinth 和 CurseForge 的官方下载地址及哈希。启动器导入时下载并校验各模组。 [packwiz 文档](https://packwiz.infra.link/)

## 安装

从 GitHub Releases 下载 0.2.0 alpha 内测版的 `BlockSpaceProgram-0.2.0.mrpack`。在启动器里导入原文件并创建全新实例。游戏平台为 Minecraft Java 版 1.21.1、NeoForge 21.1.267。客户端请选择带桌面组件的 64 位 Java 21，例如 Temurin 21。遥远地平线读取云纹理时会使用 Java AWT。 [GitHub Releases](https://github.com/jxt159753/BlockSpaceProgram-Modpack/releases) · [Eclipse Temurin 21](https://adoptium.net/temurin/releases/?version=21)

| 启动器 | 导入方法 |
| --- | --- |
| [Prism Launcher](https://prismlauncher.org/) | 选「添加实例」→「导入」，选择 `.mrpack`，安装完成后启动。 |
| [Modrinth App](https://modrinth.com/app) | 选「创建实例」→「从文件导入」，选择 `.mrpack`，打开新实例并启动。 |
| [HMCL](https://hmcl.huangyuhui.net/) | 打开「下载」→「整合包」→「安装整合包」→「从本地文件导入」，选择 `.mrpack` 后启动新实例。 |
| [PCL2](https://github.com/Meloong-Git/PCL) | 将 `.mrpack` 拖入主窗口，确认安装整合包，选择新建的版本并启动。 |

自制模组从 CurseForge 下载 `blockspaceprogram-0.4.3.jar`，项目 ID 为 `1848383`，文件 ID 为 `10078568`。启动器会按清单校验文件。 [BlockSpaceProgram 0.4.3 文件](https://www.curseforge.com/minecraft/mc-mods/blockspaceprogram/files/10078568)

自制模组 0.4.0 已移除烘焙台、烘焙零件、堆叠接口方块、附着面方块、方块整流罩和级间遮罩。升级前备份存档；用到这些内容的旧飞船和蓝图可能需要重建。新飞船使用船体方块和模板零件。 [0.4.0 更新说明](https://github.com/jxt159753/BlockSpaceProgram/releases/tag/v0.4.0)

升级到 0.4.3 后，每位玩家首次进入存档时会收到一本新手手册，已有存档也会发放。可用一本书和一块铜锭补领。 [0.4.3 更新说明](https://github.com/jxt159753/BlockSpaceProgram/releases/tag/v0.4.3)

Iris 是客户端可选项。导入时可跳过 Iris。启动器默认安装了 Iris 时，也可以在实例的模组列表里将它停用。Sodium 用于基础渲染优化。光影包需自行安装，兼容细节见「Iris 光影」。

### 单人存档

在「单人游戏」→「创建新的世界」中打开「世界」选项卡，点击「世界类型」切换至「BlockSpaceProgram 母星」（英语为 `BlockSpaceProgram Planet`），然后创建世界。母星沿东西方向环绕，周长 23,568 个区块，接缝位于 `x = ±188544`。卫星使用自制模组自带的地形，零海拔为 Y 63，无降水和液体，沿 X 轴环绕 4,712 个区块。 [环绕坐标与飞行](https://github.com/jxt159753/BlockSpaceProgram/blob/v0.4.3/docs/exotic-worlds.md#飞行与轨道地图)

从 0.1.0 沙盒版升级时请先备份。已有存档无法转换成环绕世界，须新建存档。造第一艘船可参考自制模组的玩家 Wiki。 [玩家 Wiki](https://github.com/jxt159753/BlockSpaceProgram/wiki)

### 专用服务端

准备 Java 21 和 mrpack-install 0.23.1。将上面同一个 `.mrpack` 放在工作目录中，执行以下命令。包名以 0.2.0 为例。Windows 使用下载的 `mrpack-install.exe`。安装器会下载 NeoForge 和清单标为双端或服务端的模组。 [mrpack-install 0.23.1](https://github.com/nothub/mrpack-install/releases/tag/v0.23.1)

```sh
mrpack-install ./BlockSpaceProgram-0.2.0.mrpack --server-dir server --server-file server.jar
cd server
java "@user_jvm_args.txt" -jar server.jar nogui
```

首次启动会生成 `eula.txt`。阅读并同意 Minecraft EULA 后，在该文件中设置 `eula=true`，再运行同一条 Java 命令。日志出现 `Done` 后，在客户端的「多人游戏」输入服务器地址。默认端口为 `25565`。 [Minecraft EULA](https://www.minecraft.net/eula)

0.2.0 随包提供 `server.properties`，其中 `level-type=blockspaceprogram\:planet` 会让专用服使用母星预设生成新存档。更新已有服务器时，为 mrpack-install 加上 `--exclude server.properties` 以保留原配置。要开启母星环绕，将上述设置合并到自己的配置中，并用新的 `level-name` 建档。

## 模组构成

版本、许可证和中文以发布的 JAR 为准。「自带」表示 JAR 内有 `zh_cn.json`。「缺」表示 JAR 内无简体中文语言文件。运行端为「客户端」的模组只装在客户端。

### 核心

| 模组 | 版本 | 用途 | 许可证 | 中文 | 运行端 | 来源 |
| --- | --- | --- | --- | --- | --- | --- |
| [BlockSpaceProgram](https://www.curseforge.com/minecraft/mc-mods/blockspaceprogram/files/10078568) | 0.4.3 | 用船体方块和模板零件造船，在装配台编辑船体和拼接蓝图，提供飞行、轨道层和天空渲染 | PolyForm Perimeter 1.0.1 | 自带 | 双端 | CurseForge |
| [CC: Tweaked](https://modrinth.com/mod/cc-tweaked/version/1ewzHZYg) | 1.120.2 | 地面电脑通过飞控终端查询遥测并驾驶飞船 | ComputerCraft Public License | 自带 | 双端 | Modrinth |
| [Create](https://modrinth.com/mod/create/version/UjX6dr61) | 6.0.10 | 工业与星球基地的移动机构 | 代码 MIT，美术资源 All Rights Reserved | 自带 | 双端 | Modrinth |
| [Exotic Worlds](https://modrinth.com/mod/exotic-worlds/version/BH9XbxvJ) | 1.5.5+mc1.21.1 | 为母星和卫星提供东西环绕地形及跨缝同步 | PolyForm Shield 1.0.0 | 自带 | 双端 | Modrinth |
| [Sable](https://modrinth.com/mod/sable/version/fg9dTRz9) | 2.0.6 | 近地飞行的刚体物理，与 Create 机构发生碰撞 | PolyForm Shield 1.0.0 | 缺 | 双端 | Modrinth |

### 辅助

| 模组 | 版本 | 用途 | 许可证 | 中文 | 运行端 | 来源 |
| --- | --- | --- | --- | --- | --- | --- |
| [Jade](https://modrinth.com/mod/jade/version/eYz2YBGT) | 15.10.6 | 识别准星所指的设施、零件和 Create 机构 | CC BY-NC-SA 4.0 | 自带 | 双端 | Modrinth |
| [JEI](https://modrinth.com/mod/jei/version/Eynzc0hl) | 19.76.1.484 | 在游戏里查询设施、发动机和其他零件的合成配方 | MIT | 自带 | 双端 | Modrinth |
| [MezzConfig](https://modrinth.com/mod/mezzconfig/version/V6oWFnxW) | 0.7.1 | JEI 的前置 | MIT | 自带 | 双端 | Modrinth |
| [Patchouli](https://modrinth.com/mod/patchouli/version/BIogJv2D) | 1.21.1-93-NEOFORGE | 在游戏内显示自制模组的新手手册 | CC BY-NC-SA 3.0 | 自带 | 双端 | Modrinth |
| [Controlling](https://modrinth.com/mod/controlling/version/oxEkNE0l) | 19.0.7 | 搜索飞控按键并定位与其他模组的按键冲突 | MIT | 自带 | 客户端 | Modrinth |
| [Searchables](https://modrinth.com/mod/searchables/version/iEE85X0w) | 1.0.2 | Controlling 的前置 | MIT | 自带 | 客户端 | Modrinth |
| [Sodium](https://modrinth.com/mod/sodium/version/uMOpc5uV) | 0.8.13 | 优化地形渲染，降低飞行时的渲染开销 | PolyForm Shield 1.0.0 | 缺 | 客户端 | Modrinth |
| [Distant Horizons（遥远地平线）](https://modrinth.com/mod/distanthorizons/version/9w34y8ai) | 3.3.3 | 渲染远景地形，让升空时的远景逐渐过渡到星球球面 | LGPL-3.0-only | 缺 | 客户端 | Modrinth |
| [Iris](https://modrinth.com/mod/iris/version/KduFYu4t) | 1.8.14-beta.1 | 可选光影支持，供光影环境的飞行反馈使用 | LGPL-3.0-only | 自带 | 客户端 | Modrinth |

### 输入法与优化

| 模组 | 版本 | 用途 | 许可证 | 中文 | 运行端 | 来源 |
| --- | --- | --- | --- | --- | --- | --- |
| [IMBlocker](https://modrinth.com/mod/imblocker-original/version/8WsuiiAC) | 5.6.3 | 不打字时关闭输入法，输入命令时自动切到英文 | GPL3 or higher | 自带 | 客户端 | Modrinth |
| [Cloth Config API](https://modrinth.com/mod/cloth-config/version/izKINKFg) | 15.0.140+neoforge | IMBlocker 的配置界面和配置文件 | GNU LGPLv3 | 自带 | 客户端 | Modrinth |
| [Lithium（锂）](https://modrinth.com/mod/lithium/version/DDUrRVCA) | 0.15.4+mc1.21.1 | 优化游戏逻辑，主要在服务端 | LGPL-3.0-only | 缺 | 双端 | Modrinth |
| [FerriteCore](https://modrinth.com/mod/ferrite-core/version/x7kQWVju) | 7.0.3 | 降低内存占用 | MIT | 缺 | 双端 | Modrinth |
| [ModernFix](https://modrinth.com/mod/modernfix/version/bxqTIGhS) | 5.28.0+mc1.21.1 | 缩短启动时间，降低内存占用 | GNU LGPL 3.0 | 自带 | 双端 | Modrinth |
| [ImmediatelyFast](https://modrinth.com/mod/immediatelyfast/version/EJzmEPZV) | 1.6.15+1.21.1 | 优化界面、文字和实体的绘制 | LGPL-3.0-or-later | 缺 | 客户端 | Modrinth |
| [EntityCulling](https://modrinth.com/mod/entityculling/version/8uamSG2K) | 1.12.2 | 不渲染被遮挡的实体和方块实体 | tr7zw Protective License | 自带 | 客户端 | Modrinth |
| [Noisium](https://modrinth.com/mod/noisium/version/nJBE6tif) | 2.3.0+mc1.21-1.21.1 | 加快世界生成，包括单人存档 | LGPL-3.0 | 缺 | 双端 | Modrinth |

## 配置

整合包在 `server.properties` 中预设新存档的世界类型。模组默认配置在首次启动时自动生成。画质、光影、输入法和鼠标设置由玩家自行调整。NeoForge 21.1 的全局服务端配置位于 `config/`，例如 `config/blockspaceprogram-server.toml`。存档内的 `serverconfig/` 只覆盖该世界。

客户端配置 `config/patchouli-client.toml` 将 `inventoryButtonBook` 设为 `blockspaceprogram:guide`。点击生存物品栏原配方书位置的按钮即可打开手册。合成配方可通过 JEI 查询。

## 输入法

IMBlocker 在没有文本框获得焦点时关闭输入法，让行走和飞行按键直接生效。聊天栏和文本框获得焦点后再打开输入法，聊天栏输入 `/` 开头的命令时自动切到英文。Cloth Config 提供它的配置界面和配置文件。

下表来自 IMBlocker 的平台支持说明。本整合包尚未验证各平台的中文输入行为。 [IMBlocker 功能与平台支持](https://modrinth.com/mod/imblocker-original)

| 功能 | Windows | macOS | Linux X11 | Linux Wayland |
| --- | --- | --- | --- | --- |
| 自动开关输入法、命令切英文 | 上游支持 | 上游支持 | 上游支持 | 上游支持 |
| 候选框跟随文本光标 | 上游支持 | 上游支持 | 上游支持 | 上游要求 Minecraft 26.1+ 或额外的 HDR 模组；本包为 1.21.1，未包含该模组 |
| 在游戏内绘制候选框 | 上游支持 | 上游不支持 | 上游不支持 | 上游不支持 |

从主菜单的「模组」选中 IMBlocker，再打开「配置」：

- 使用中州韵（小狼毫、鼠须管或 fcitx5-rime）时，在「基础设置」中把「英文状态实现方式」（`englishStateImpl`）改为 `RIME`。
- 输入法不能自动切到英文时，将同一项改为 `DISABLE_IM`，需要打字时用「解锁输入法」热键开启，默认为右 Shift。
- Windows 独占全屏看不到系统候选框时，在「Windows 兼容设置」中开启「启用游戏内输入法」（`enableIngameIME`）。通常保留默认值。

这些设置保存在实例的 `config/imblocker.json`，不随整合包分发。轨道地图的机动节点输入 `12.5` 若变成全角标点，可尝试把「首选中英文状态」（`primaryEnglishState`）设为 `ENG`。这也会让 JEI、铁砧等文本框从英文开始，聊天栏不受此项影响；本包保留默认值，相关行为待复测。

## 优化模组

本包已包含 Sodium、Distant Horizons、Lithium、FerriteCore、ModernFix、ImmediatelyFast、EntityCulling 和 Noisium，另含可选的 Iris 光影支持。Noisium 同时装在客户端和专用服，用于单人存档和服务端的世界生成。IMBlocker、Cloth Config、ImmediatelyFast 和 EntityCulling 只随客户端安装。

不要自行加装 Moonrise、C2ME 或 ScalableLux。Moonrise 替换了自制模组在单人存档中注入的区块卸载方法；C2ME 重写区块系统；Sable 2.0.6 声明与所有版本的 ScalableLux 不兼容。 [BlockSpaceProgram 0.4.3 兼容说明](https://github.com/jxt159753/BlockSpaceProgram/blob/v0.4.3/docs/modrinth.md#已知限制)

同时装锂和 ModernFix 时，日志预期会出现 `Method overwrite conflict`：两者都改写了 `Biome.getTemperature` 和 `SortedArraySet.removeIf`，最终由锂生效，ModernFix 的实现被跳过。这两项记录不影响游戏。其他方法的冲突请附上日志反馈。 [实测兼容说明](https://github.com/jxt159753/BlockSpaceProgram/blob/v0.4.3/docs/modrinth.md#安装)

## 内测反馈

使用「内测反馈」表单报告问题，填写整合包版本、启动器、操作系统、显卡与驱动、游戏模式和复现步骤。上传 `logs/latest.log`；崩溃时另附 `crash-reports/` 中对应的报告。输入法、光影包名称和截图可以帮助定位问题。表单会自动添加 `内测反馈` 标签。 [填写内测反馈](https://github.com/jxt159753/BlockSpaceProgram-Modpack/issues/new?template=playtest.yml)

## Iris 光影

包含 jxt159753/BlockSpaceProgram#52 修复的版本会在光影合成后绘制天空、卫星相位和星球球面。地形光照和阴影仍由光影包绘制。光影包自己的云和天空特效可能被覆盖。 [天空渲染兼容 Iris](https://github.com/jxt159753/BlockSpaceProgram/issues/52)

卫星维度 `blockspaceprogram:moon` 默认使用光影包的主世界程序。天空是黑色，远处地形仍可能带有大气雾。用下列配置让卫星走末地程序并关闭距离雾。末地程序会改变月面的光照和色调。

1. 在游戏实例的 `shaderpacks/` 目录复制一份光影包 ZIP。
2. 编辑副本内的 `shaders/dimension.properties`。在现有的 `dimension.world1` 行末加一个空格和 `blockspaceprogram:moon`。保留该行原有的末地 ID。
3. 在 ZIP 旁边编辑同名的 `.txt` 配置，例如 `我的光影.zip.txt`。更新下表列出的选项，其他选项沿用原值。
4. 在 Iris 中选中修改后的光影包并应用。 [Iris 维度映射](https://shaders.properties/current/reference/miscellaneous/dimension_properties/)

| 实测光影包 | 卫星去雾选项 |
| --- | --- |
| Complementary Reimagined r5.5.1 | `BORDER_FOG=false` |
| BSL v10.1.3 | `FOG_DENSITY_END=0.00`、`FAR_VANILLA_FOG=1`（仅主世界）、`LIGHT_SHAFT_END_SMOKE=0.00` |

母星的昼夜跟随轨道时钟。光影包用固定倾角计算太阳和阴影，即使赤道方向匹配，高纬度仍可能有偏差。BSL 的默认太阳倾角为 −40°，在赤道也可能偏离模组中的太阳。

实测使用 Minecraft 1.21.1、NeoForge 21.1.267、Sable 2.0.6 专用服。客户端使用 Sodium 0.8.13 和 Iris 1.8.14-beta.1。 [Complementary Reimagined](https://modrinth.com/shader/complementary-reimagined) · [BSL 10.1.3](https://modrinth.com/shader/bsl-shaders/version/10.1.3)

## 遥远地平线

遥远地平线随客户端安装。升空时，远景会逐渐融入自制模组绘制的星球球面。可在客户端调节远景距离。使用 Iris 光影时，选用支持遥远地平线的光影包。卫星低处的远景可能出现蓝点，来自远景生成时填入的水。 [渲染联动与已知限制](https://github.com/jxt159753/BlockSpaceProgram/blob/v0.4.3/docs/sky.md#distant-horizons)

## 参与开发

issue、分支、提交和 PR 的要求见项目约定。导出、验收和打标签见发布说明。 [AGENTS.md](AGENTS.md) · [发布说明](docs/release.md) · [更新日志](CHANGELOG.md)

### 同步 Prism 实例

安装 Python 3.11+ 和 packwiz，将 `packwiz` 加入 `PATH`。Windows 可用 `--packwiz "C:\工具\packwiz.exe"` 指定可执行文件。以下命令从仓库根目录运行。

```powershell
python -m pip install tomlkit==0.13.3
python scripts/sync_prism.py "C:\PrismLauncher\instances\BlockSpaceProgram" --defaults "C:\全新实例\minecraft\config"
python scripts/sync_prism.py --bsp-file-id 10078568
```

实例参数可以指向 Prism 实例根目录或含 `mods/.index/` 的游戏目录。同步时跳过禁用模组，保留已有模组的 `side` 和可选设置。新模组的运行端依据 JAR 里的依赖和客户端限制核对，无法判定时会提示复核。实例未启用的清单条目只列出，按需手动删除。

自制模组通过 `--bsp-file-id` 指定 CurseForge 的发布文件。命令固定使用项目 `1848383`，从官方接口下载，核对 JAR 的模组标识和版本，再写入官方 CDN 地址、SHA-512 及 CurseForge 更新标识。这样导出的包按地址下载自制模组，JAR 不进入覆盖文件。已使用 CurseForge 来源时，旧的 `--bsp-version` 命令会提示改用文件 ID，避免把来源改回 GitHub。两种更新方式和实例同步都会运行 `packwiz refresh`。

`--defaults` 指向用相同版本生成的默认 `config/`，用于跳过未改动的配置。省略时，脚本同步允许入库的配置，由维护者核对差异。提交前检查 `git diff`，只保留有试玩理由的非默认配置，并在本文的「配置」一节记录。 [不进仓库的内容](AGENTS.md#不进仓库的内容)

## 许可证

本仓库的清单、配置、脚本、任务和数据包使用 Mozilla Public License 2.0。以 MPL-2.0 发布的文件，修改后再分发时仍须以 MPL-2.0 提供源码。 [许可证](LICENSE)

整合包内的模组各自沿用原许可证，见「模组构成」表。仓库和发布包都不收录第三方 JAR，清单只记录官方下载地址和哈希。

BlockSpaceProgram 0.4.3 的 Required Notice 为 `Copyright 2026 jxt159753 (https://github.com/jxt159753/BlockSpaceProgram)`。 [BlockSpaceProgram 0.4.3 许可证](https://github.com/jxt159753/BlockSpaceProgram/blob/v0.4.3/LICENSE)

CC: Tweaked 使用 ComputerCraft Public License 1.0。 [CC:Tweaked 许可证](https://github.com/cc-tweaked/CC-Tweaked/blob/c7ccc20c756bdd437b09908840485a0e15dc7d7b/LICENSES/LicenseRef-CCPL.txt)
