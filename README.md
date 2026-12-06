# BlockSpaceProgram 整合包

BlockSpaceProgram 是一个受《坎巴拉太空计划》启发的 Minecraft 整合包，基于 Minecraft 1.21.1 和 NeoForge。玩家用船体方块和模板零件组装飞船，也可在装配台直接编辑船体、覆盖和拼接蓝图，并在天体附近的飞行模拟与轨道传播之间切换。工业、物理、任务和地形优先采用现有模组，现有模组覆盖不到的部分由自制模组补齐。 [项目路线图](https://github.com/jxt159753/BlockSpaceProgram/issues/24) · [自制模组仓库](https://github.com/jxt159753/BlockSpaceProgram)

本仓库用 packwiz 维护整合包清单和配置。0.1.0 alpha 是沙盒版，沿用自制模组的原版材料配方。0.2.0 加入母星环绕。任务和科技树由后续版本加入。 [母星环绕 #2](https://github.com/jxt159753/BlockSpaceProgram-Modpack/issues/2) · [生涯模式 #3](https://github.com/jxt159753/BlockSpaceProgram-Modpack/issues/3)

## 仓库内容

| 路径 | 内容 |
| --- | --- |
| `pack.toml` | 整合包版本，以及 Minecraft 和 NeoForge 的版本 |
| `index.toml` | 整合包内每个文件的路径和 SHA-256，由 `packwiz refresh` 生成 |
| `mods/*.pw.toml` | 每个模组一个元数据文件，记录下载地址、哈希和运行端 |
| `server.properties` | 专用服新建存档时使用的世界预设 |
| `scripts/sync_prism.py` | 从 Prism 实例同步模组和配置，或更新自制模组版本 |
| `AGENTS.md`、`CLAUDE.md` | 参与开发的要求 |

`.mrpack` 记录 Modrinth 和 GitHub Release 的官方下载地址及哈希。启动器导入时下载并校验各模组。 [packwiz 文档](https://packwiz.infra.link/)

## 安装

从 GitHub Releases 下载对应版本的 `.mrpack`。在启动器里导入原文件并创建全新实例。游戏平台为 Minecraft Java 版 1.21.1、NeoForge 21.1.267。客户端请选择带桌面组件的 64 位 Java 21，例如 Temurin 21。遥远地平线读取云纹理时会使用 Java AWT。 [GitHub Releases](https://github.com/jxt159753/BlockSpaceProgram-Modpack/releases) · [Eclipse Temurin 21](https://adoptium.net/temurin/releases/?version=21)

| 启动器 | 导入方法 |
| --- | --- |
| [Prism Launcher](https://prismlauncher.org/) | 选「添加实例」→「导入」，选择 `.mrpack`，安装完成后启动。 |
| [Modrinth App](https://modrinth.com/app) | 选「创建实例」→「从文件导入」，选择 `.mrpack`，打开新实例并启动。 |
| [HMCL](https://hmcl.huangyuhui.net/) | 打开「下载」→「整合包」→「安装整合包」→「从本地文件导入」，选择 `.mrpack` 后启动新实例。 |
| [PCL2](https://github.com/Meloong-Git/PCL) | 将 `.mrpack` 拖入主窗口，确认安装整合包，选择新建的版本并启动。 |

Prism 会提示整合包含有来自 GitHub Release 的自制模组。核对提示中的 `blockspaceprogram-0.4.0.jar` 与本版清单后继续。 [BlockSpaceProgram 0.4.0 发布](https://github.com/jxt159753/BlockSpaceProgram/releases/tag/v0.4.0)

自制模组 0.4.0 已移除烘焙台、烘焙零件、堆叠接口方块、附着面方块、方块整流罩和级间遮罩。升级前备份存档；用到这些内容的旧飞船和蓝图可能需要重建。新飞船使用船体方块和模板零件。 [0.4.0 更新说明](https://github.com/jxt159753/BlockSpaceProgram/releases/tag/v0.4.0)

Iris 是客户端可选项。导入时可跳过 Iris。启动器默认安装了 Iris 时，也可以在实例的模组列表里将它停用。Sodium 用于基础渲染优化。光影包需自行安装，兼容细节见「Iris 光影」。

### 单人存档

在「单人游戏」→「创建新的世界」中打开「世界」选项卡，点击「世界类型」切换至「BlockSpaceProgram 母星」（英语为 `BlockSpaceProgram Planet`），然后创建世界。母星沿东西方向环绕，周长 23,568 个区块，接缝位于 `x = ±188544`。卫星使用自制模组自带的地形，零海拔为 Y 63，无降水和液体，沿 X 轴环绕 4,712 个区块。 [环绕坐标与飞行](https://github.com/jxt159753/BlockSpaceProgram/blob/v0.4.0/docs/exotic-worlds.md#飞行与轨道地图)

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
| [BlockSpaceProgram](https://github.com/jxt159753/BlockSpaceProgram/releases/tag/v0.4.0) | 0.4.0 | 用船体方块和模板零件造船，在装配台编辑船体和拼接蓝图，提供飞行、轨道层和天空渲染 | PolyForm Perimeter 1.0.1 | 自带 | 双端 | GitHub Release |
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

## 配置

整合包在 `server.properties` 中预设新存档的世界类型。模组默认配置在首次启动时自动生成。画质、光影和鼠标设置由玩家自行调整。NeoForge 21.1 的全局服务端配置位于 `config/`，例如 `config/blockspaceprogram-server.toml`。存档内的 `serverconfig/` 只覆盖该世界。

客户端配置 `config/patchouli-client.toml` 将 `inventoryButtonBook` 设为 `blockspaceprogram:guide`。装有自制模组的新手手册时，生存物品栏的配方书按钮会打开手册。合成配方可通过 JEI 查询。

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

遥远地平线随客户端安装。升空时，远景会逐渐融入自制模组绘制的星球球面。可在客户端调节远景距离。使用 Iris 光影时，选用支持遥远地平线的光影包。卫星低处的远景可能出现蓝点，来自远景生成时填入的水。 [渲染联动与已知限制](https://github.com/jxt159753/BlockSpaceProgram/blob/v0.4.0/docs/sky.md#distant-horizons)

## 参与开发

issue、分支、提交和 PR 的要求见项目约定。导出、验收和打标签见发布说明。 [AGENTS.md](AGENTS.md) · [发布说明](docs/release.md) · [更新日志](CHANGELOG.md)

### 同步 Prism 实例

安装 Python 3.11+ 和 packwiz，将 `packwiz` 加入 `PATH`。Windows 可用 `--packwiz "C:\工具\packwiz.exe"` 指定可执行文件。以下命令从仓库根目录运行。

```powershell
python -m pip install tomlkit==0.13.3
python scripts/sync_prism.py "C:\PrismLauncher\instances\BlockSpaceProgram" --defaults "C:\全新实例\minecraft\config"
python scripts/sync_prism.py --bsp-version 0.4.0
```

实例参数可以指向 Prism 实例根目录或含 `mods/.index/` 的游戏目录。同步时跳过禁用模组，保留已有模组的 `side` 和可选设置。新模组的运行端依据 JAR 里的依赖和客户端限制核对，无法判定时会提示复核。实例未启用的清单条目只列出，按需手动删除。自制模组只通过 `--bsp-version` 更新。该命令下载 GitHub Release 的正式 JAR、核对并写入哈希。两种操作都会运行 `packwiz refresh`。

`--defaults` 指向用相同版本生成的默认 `config/`，用于跳过未改动的配置。省略时，脚本同步允许入库的配置，由维护者核对差异。提交前检查 `git diff`，只保留有试玩理由的非默认配置，并在本文的「配置」一节记录。 [不进仓库的内容](AGENTS.md#不进仓库的内容)

## 许可证

本仓库的清单、配置、脚本、任务和数据包使用 Mozilla Public License 2.0。以 MPL-2.0 发布的文件，修改后再分发时仍须以 MPL-2.0 提供源码。 [许可证](LICENSE)

整合包内的模组各自沿用原许可证，见「模组构成」表。仓库和发布包都不收录第三方 JAR，清单只记录官方下载地址和哈希。

BlockSpaceProgram 0.4.0 的 Required Notice 为 `Copyright 2026 jxt159753 (https://github.com/jxt159753/BlockSpaceProgram)`。 [BlockSpaceProgram 0.4.0 许可证](https://github.com/jxt159753/BlockSpaceProgram/blob/v0.4.0/LICENSE)

CC: Tweaked 使用 ComputerCraft Public License 1.0。 [CC:Tweaked 许可证](https://github.com/cc-tweaked/CC-Tweaked/blob/c7ccc20c756bdd437b09908840485a0e15dc7d7b/LICENSES/LicenseRef-CCPL.txt)
