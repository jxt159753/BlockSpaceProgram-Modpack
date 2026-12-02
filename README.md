# BlockSpaceProgram 整合包

BlockSpaceProgram 是一个受《坎巴拉太空计划》启发的 Minecraft 整合包，基于 Minecraft 1.21.1 和 NeoForge。玩家把方块结构制成零件，组装飞船，并在天体附近的飞行模拟与轨道传播之间切换。工业、物理、任务和地形优先采用现有模组，现有模组覆盖不到的部分由自制模组补齐。 [项目路线图](https://github.com/jxt159753/BlockSpaceProgram/issues/24) · [自制模组仓库](https://github.com/jxt159753/BlockSpaceProgram)

本仓库用 packwiz 维护整合包清单，存放模组元数据、配置、KubeJS 脚本、任务和数据包。需要写代码的缺口在自制模组仓库开发，整合包按版本引用它的发布文件。

## 仓库内容

| 路径 | 内容 |
| --- | --- |
| `pack.toml` | 整合包版本，以及 Minecraft 和 NeoForge 的版本 |
| `index.toml` | 整合包内每个文件的路径和 SHA-256，由 `packwiz refresh` 生成 |
| `mods/*.pw.toml` | 每个模组一个元数据文件，记录下载地址、哈希和运行端 |
| `config/` | 模组配置。NeoForge 21.1 的服务端配置也放在这里 |
| `AGENTS.md`、`CLAUDE.md` | 参与开发的要求 |

仓库不含模组 JAR。启动器安装整合包时，按 `.pw.toml` 中的地址从 Modrinth、CurseForge 或 GitHub Release 下载，并校验哈希。存档、日志、缓存、`options.txt`、启动器的实例文件和含令牌的配置都不进仓库，完整列表见 `AGENTS.md`。 [packwiz 文档](https://packwiz.infra.link/)

## 安装

整合包尚未发布。0.1.0 沙盒版将以 Modrinth 整合包（`.mrpack`）发布到 GitHub Release，各启动器的导入方法随发布补充（#1）。

开发版可以在 Prism Launcher 中用 packwiz-installer 同步。以下步骤尚未在本整合包上实测。

1. 新建实例：Minecraft 1.21.1，NeoForge 版本与 `pack.toml` 一致。
2. 把 `packwiz-installer-bootstrap.jar` 放进实例的 `minecraft/` 目录。
3. 在实例设置的「自定义命令」中填写启动前命令：`"$INST_JAVA" -jar packwiz-installer-bootstrap.jar https://raw.githubusercontent.com/jxt159753/BlockSpaceProgram-Modpack/main/pack.toml`
4. 每次启动前，packwiz-installer 按清单下载或更新模组和配置。

来自 CurseForge 的模组能否自动下载尚未验证。 [packwiz-installer-bootstrap](https://github.com/packwiz/packwiz-installer-bootstrap/releases)

## 模组构成

版本、许可证和中文取自各模组 JAR 中的 `neoforge.mods.toml` 和语言文件，2026-12-02 核对。「中文」一列中，「自带」表示 JAR 内有 `zh_cn.json`，「缺」表示只有 `en_us.json`，「—」表示没有语言文件。运行端为「客户端」的模组不装在服务端。

### 核心

| 模组 | 版本 | 用途 | 许可证 | 中文 | 运行端 | 来源 |
| --- | --- | --- | --- | --- | --- | --- |
| [BlockSpaceProgram](https://github.com/jxt159753/BlockSpaceProgram/releases/tag/v0.2.0) | 0.2.0 | 自制模组：零件烘焙、飞船装配与飞行、轨道层、天空渲染 | MIT | 自带 | 双端 | GitHub Release |
| [CC: Tweaked](https://modrinth.com/mod/cc-tweaked/version/2jhB1Ii4) | 1.122.0 | 地面电脑通过飞控终端查询遥测并驾驶飞船 | ComputerCraft Public License | 自带 | 双端 | Modrinth |
| [Create](https://modrinth.com/mod/create/version/UjX6dr61) | 6.0.10 | 工业与星球基地的移动机构 | 代码 MIT，美术资源 All Rights Reserved | 自带 | 双端 | Modrinth |
| [Exotic Worlds](https://modrinth.com/mod/exotic-worlds/version/BH9XbxvJ) | 1.5.5 | 母星主世界东西无缝环绕，评估中（#2） | PolyForm Shield 1.0.0 | 自带 | 双端 | Modrinth |
| [Sable](https://modrinth.com/mod/sable/version/fg9dTRz9) | 2.0.6 | 近地飞行的刚体物理，与 Create 机构发生碰撞 | PolyForm Shield 1.0.0 | 缺 | 双端 | Modrinth |

### 任务与脚本

| 模组 | 版本 | 用途 | 许可证 | 中文 | 运行端 | 来源 |
| --- | --- | --- | --- | --- | --- | --- |
| [Architectury API](https://www.curseforge.com/projects/419699) | 13.0.12 | FTB 系列模组的前置 | LGPL-3.0 | — | 双端 | CurseForge |
| [FTB Library](https://www.curseforge.com/projects/404465) | 2101.1.40 | FTB Quests 和 FTB Teams 的前置 | All Rights Reserved | 自带 | 双端 | CurseForge |
| [FTB Quests](https://www.curseforge.com/projects/289412) | 2101.1.39 | 任务书，是否沿用由 #8 决定 | All Rights Reserved | 自带 | 双端 | CurseForge |
| [FTB Teams](https://www.curseforge.com/projects/404468) | 2101.1.12 | 队伍。装了它时，自制模组按队伍记录设施等级 | All Rights Reserved | 缺 | 双端 | CurseForge |
| [KubeJS](https://modrinth.com/mod/kubejs/version/GDXCpKlp) | 2101.7.2-build.381 | 脚本：配方、合同，以及与自制模组事件的联动（#3） | LGPL-3.0 | — | 双端 | Modrinth |
| [Rhino](https://modrinth.com/mod/rhino/version/SqkDvOLG) | 2101.2.8-build.91 | KubeJS 的前置 | MPL-2.0 | — | 双端 | Modrinth |

### 思索场景

| 模组 | 版本 | 用途 | 许可证 | 中文 | 运行端 | 来源 |
| --- | --- | --- | --- | --- | --- | --- |
| [Ponder for KubeJS](https://modrinth.com/mod/ponder-kjs/version/BqhDf7W8) | 2.4.0 | 用 KubeJS 脚本编写思索场景 | MIT | — | 客户端 | Modrinth |
| [Ponderer Lib](https://www.curseforge.com/projects/1808352) | 0.1.2 | Ponderer 的前置 | MIT | 自带 | 双端 | CurseForge |
| [Ponderer](https://modrinth.com/mod/the-ponderer/version/nIMhePBz) | 1.12.1 | 在游戏内编辑思索（Ponder）场景 | MIT | 自带 | 双端 | Modrinth |

### 配方与信息

| 模组 | 版本 | 用途 | 许可证 | 中文 | 运行端 | 来源 |
| --- | --- | --- | --- | --- | --- | --- |
| [AppleSkin](https://modrinth.com/mod/appleskin/version/uAKA6Laj) | 3.0.9 | 显示食物的饱和度 | Unlicense | 自带 | 双端 | Modrinth |
| [Better Advanced Tooltips](https://modrinth.com/mod/better-advanced-tooltips/version/uPFbnD32) | 2101.1.0-build.5 | 在高级提示框（F3+H）中显示物品的标签和组件 | MIT | 缺 | 双端 | Modrinth |
| [EMI](https://modrinth.com/mod/emi/version/5sIPA1To) | 1.1.24 | 配方查看。#1 要求与 JEI 二选一 | MIT | 自带 | 双端 | Modrinth |
| [Jade](https://modrinth.com/mod/jade/version/eYz2YBGT) | 15.10.6 | 显示准星所指方块的信息 | CC BY-NC-SA 4.0 | 自带 | 双端 | Modrinth |
| [JEI](https://modrinth.com/mod/jei/version/Eynzc0hl) | 19.76.1.484 | 配方查看 | MIT | 自带 | 双端 | Modrinth |
| [MezzConfig](https://modrinth.com/mod/mezzconfig/version/V6oWFnxW) | 0.7.1 | JEI 的前置 | MIT | 自带 | 双端 | Modrinth |
| [Polymorph](https://modrinth.com/mod/polymorph/version/9yWvrF5o) | 1.2.0 | 多个配方冲突时选择产物 | LGPL-3.0-or-later | 自带 | 双端 | Modrinth |

### 界面与画面

| 模组 | 版本 | 用途 | 许可证 | 中文 | 运行端 | 来源 |
| --- | --- | --- | --- | --- | --- | --- |
| [Better Advancements](https://modrinth.com/mod/better-advancements/version/FjTYILOi) | 0.4.3.21 | 进度界面 | Don't Be a Jerk 非商业许可 | 缺 | 客户端 | Modrinth |
| [BetterF3](https://modrinth.com/mod/betterf3/version/maXNB1dn) | 11.0.3 | 可定制的 F3 调试界面 | MIT | 自带 | 客户端 | Modrinth |
| [Catalogue](https://www.curseforge.com/projects/459701) | 1.11.2 | 模组列表界面 | MIT | 自带 | 客户端 | CurseForge |
| [Cloth Config API](https://modrinth.com/mod/cloth-config/version/izKINKFg) | 15.0.140 | BetterF3 的前置 | LGPL-3.0 | 自带 | 双端 | Modrinth |
| [Configured](https://www.curseforge.com/projects/457570) | 2.6.3 | 在游戏内修改模组配置 | LGPL-3.0 | 缺 | 客户端 | CurseForge |
| [Controlling](https://modrinth.com/mod/controlling/version/oxEkNE0l) | 19.0.7 | 搜索按键绑定 | MIT | 自带 | 客户端 | Modrinth |
| [Drippy Loading Screen](https://modrinth.com/mod/drippy-loading-screen/version/MVgsDsSB) | 3.1.5 | 自定义加载画面，FancyMenu 的附属 | DSMSL 3.1 | 自带 | 客户端 | Modrinth |
| [FancyMenu](https://modrinth.com/mod/fancymenu/version/gooTwZ0B) | 3.11.0 | 自定义主菜单 | DSMSL 3.1 | 自带 | 双端 | Modrinth |
| [IMBlocker](https://modrinth.com/mod/imblocker-original/version/8WsuiiAC) | 5.6.3 | 不在输入框时自动关闭输入法 | GPL-3.0-or-later | 自带 | 客户端 | Modrinth |
| [Iris](https://modrinth.com/mod/iris/version/KduFYu4t) | 1.8.14-beta.1 | 光影，见「Iris 光影」一节 | LGPL-3.0 | 自带 | 客户端 | Modrinth |
| [Konkrete](https://modrinth.com/mod/konkrete/version/stJDU839) | 1.9.9 | FancyMenu 的前置 | Apache-2.0 | — | 双端 | Modrinth |
| [Melody](https://modrinth.com/mod/melody/version/efcdRVZP) | 1.0.10 | FancyMenu 的前置，播放背景音乐 | MIT | — | 客户端 | Modrinth |
| [Mouse Tweaks](https://modrinth.com/mod/mouse-tweaks/version/9I21YYxf) | 2.26.1 | 容器中的鼠标拖动和滚轮操作 | BSD-3-Clause | — | 客户端 | Modrinth |
| [Searchables](https://modrinth.com/mod/searchables/version/iEE85X0w) | 1.0.2 | Controlling 的前置 | MIT | 自带 | 客户端 | Modrinth |
| [Sodium](https://modrinth.com/mod/sodium/version/uMOpc5uV) | 0.8.13 | 渲染优化 | PolyForm Shield 1.0.0 | 缺 | 客户端 | Modrinth |

## 状态

整合包尚未发布。清单、打包和 0.1.0 沙盒版的发布在 #1 中跟进。现在的清单取自维护者的 Prism 实例，与 #1 的目标还有几处差异，例如 7 个模组来自 CurseForge，JEI 与 EMI 同时在清单中。完整列表见 #1 的「验收记录」。 [整合包清单、打包与发布 #1](https://github.com/jxt159753/BlockSpaceProgram-Modpack/issues/1)

自制模组的 Modrinth 项目正在审核，清单暂时引用 GitHub Release 的 0.2.0。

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

## 参与开发

issue、分支、提交和 PR 的要求见 [AGENTS.md](AGENTS.md)。

## 许可证

本仓库的清单、配置、脚本、任务和数据包使用 Mozilla Public License 2.0。以 MPL-2.0 发布的文件，修改后再分发时仍须以 MPL-2.0 提供源码。 [许可证](LICENSE)

整合包内的模组各自沿用原许可证，见「模组构成」表。仓库和发布包都不收录第三方 JAR，清单只记录官方下载地址和哈希。

CC: Tweaked 使用 ComputerCraft Public License 1.0。 [CC:Tweaked 许可证](https://github.com/cc-tweaked/CC-Tweaked/blob/c7ccc20c756bdd437b09908840485a0e15dc7d7b/LICENSES/LicenseRef-CCPL.txt)
