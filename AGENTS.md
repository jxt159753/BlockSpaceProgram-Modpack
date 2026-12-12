# BlockSpaceProgram 整合包项目要求

本文件是所有参与者共同遵守的项目要求，包括 Codex、Claude 和其他编程助手。Claude 另读 `CLAUDE.md` 中的补充说明。

## 项目定位

本仓库是 BlockSpaceProgram 整合包，受《坎巴拉太空计划》启发。工业、物理、任务和地形优先交给现有模组，现有模组覆盖不到的部分由自制模组 BlockSpaceProgram 补齐。 [路线图](https://github.com/jxt159753/BlockSpaceProgram/issues/24) · [自制模组仓库](https://github.com/jxt159753/BlockSpaceProgram)

- 目标环境为 Minecraft 1.21.1 和 NeoForge，具体版本以 `pack.toml` 为准。
- 本仓库存放清单、配置、KubeJS 脚本、任务和数据包，不写 Java 代码。需要写代码的缺口在自制模组仓库开 issue。
- 加入新模组或编写脚本之前，先确认现有模组能否覆盖。

## 分工

| 角色 | 负责 | 不做 |
| --- | --- | --- |
| Claude | 写 issue 和设计决策，选定模组，维护路线图中整合包的部分和本文件，按需审查 PR | 默认不改清单、配置、脚本和任务 |
| Codex | 按 issue 修改清单、配置、KubeJS 脚本、任务和数据包，测试，编写玩家文档，提交 PR | 不自行增删 issue 未列出的模组 |
| 维护者 | 在 Prism Launcher 实例中试玩和调整，拍板设计决策，合并 PR | |

一般流程：issue → `codex/issue-<编号>-<英文短名>` 分支 → PR → 维护者合并。带 `设计决策` 标签的 issue 先由 Codex 做原型验证，维护者拍板后把结论写进 issue 的「决定」一节。

## 架构约束

### 清单

- 清单使用 packwiz 格式。`pack.toml` 和 `index.toml` 放在仓库根目录，每个模组一个 `mods/<slug>.pw.toml`。
- 仓库不提交模组 JAR。任何格式的发布包都不把第三方 JAR 放进 `overrides/`。模组只通过 `.pw.toml` 引用官方下载地址和哈希。
- 0.2.0 内测版通过 GitHub Release 分发 `.mrpack` 和 `SHA256SUMS`。后续是否增加发布平台由维护者决定（#8）。清单保持与平台无关。 [发布流程](docs/release.md)
- 新增模组时，优先选同时在 Modrinth 和 CurseForge 上的模组，引用 Modrinth 上的文件。上传到 Modrinth 的 `.mrpack` 只允许 `cdn.modrinth.com`、`github.com`、`raw.githubusercontent.com` 和 `gitlab.com` 的下载地址。CurseForge 整合包对非 CurseForge 文件的要求尚未验证。
- 只在 CurseForge 上的模组会限制可选的平台。新增这类模组前，先在 issue 中确认。任务模组的选择见 #8。
- `.pw.toml` 的 `side` 要按模组 JAR 中 `neoforge.mods.toml` 声明的依赖核对，不直接采用 Prism 或 Modrinth 页面的标注。Prism 曾把 FTB Quests、FTB Library 和 FTB Teams 标成 `server`，这样客户端不会安装它们。客户端专用的模组标为 `client`，不进服务端包。
- 新增、删除或改动随包分发的文件，或调整 `.packwizignore` 后，运行 `packwiz refresh`，将更新后的 `index.toml` 和 `pack.toml` 一起提交。
- `.gitattributes` 关闭了换行符转换。packwiz 按文件字节计算哈希，不要改动这一项。
- 不属于游戏目录的文件写进 `.packwizignore`，例如 `README.md`、`AGENTS.md`、`docs/`、`scripts/` 和 `.github/`。
- 整合包版本从 0.1.0 开始，与自制模组的版本号互不绑定。

### 不进仓库的内容

从 Prism 实例同步到仓库时，下列文件和目录一律不复制：

- 玩家数据：`saves/`、`screenshots/`、`logs/`、`crash-reports/`、`options.txt`、`usercache.json`、`usernamecache.json`
- 启动器文件：`instance.cfg`、`mmc-pack.json`、`.packignore`、`icon.png`，以及 `mods/` 中的 JAR。`mods/.index/` 中的 `.pw.toml` 核对 `side` 后放进仓库的 `mods/`。
- 运行时缓存：`.mixin.out/`、`.sable/`、`blockspaceprogram/`（自制模组的颜色图缓存）、`downloads/`、`fancymenu_data/`、`local/`
- 与机器相关或含密钥的文件：`config/sodium-fingerprint.json`、`config/fancymenu/user_variables.db`、`config/*.bak`，以及含认证令牌的 KubeJS 网页服务配置 `kubejs/config/web_server.json`

### 配置

- NeoForge 21.1 的服务端配置放在 `config/<模组>-server.toml`，对所有世界生效。`saves/<世界>/serverconfig/` 只覆盖单个世界，整合包不使用。
- 仓库只放与默认值不同的配置，并在 README 中说明每一项的原因（#1）。例如 `config/patchouli-client.toml` 将生存物品栏的手册入口指向 `blockspaceprogram:guide`。 [配置](README.md#配置)
- 玩家个人偏好的客户端配置，例如画质、按键和界面布局，没有明确理由时不放进仓库。整合包更新时，这些文件可能覆盖玩家自己的设置。

### 与自制模组的边界

- issue 的依赖只能从整合包指向自制模组。整合包 issue 可以依赖自制模组的 issue，自制模组的 issue 不依赖整合包 issue。整合包需要新接口时，在自制模组仓库另开 issue。
- 自制模组的数值和内容用同 ID 的数据包或配置覆盖，不修改自制模组的 JAR。例如卫星地形用数据包覆盖 `data/blockspaceprogram/dimension/moon.json`（#2）。
- 脚本、任务和数据包按清单锁定的自制模组版本引用注册 ID。自制模组在 1.0.0 前允许改名或删除 ID，升级时检查变更记录，在同一 PR 中更新受影响的引用。从自制模组 1.0.0 起，注册 ID 不再改名。
- 自制模组的验收不依赖整合包。整合包实例上的复测写在本仓库的 issue 里，例如 #6。
- 清单只引用已公开发布的自制模组。用 `python3 scripts/sync_prism.py --bsp-file-id <文件 ID>` 更新 CurseForge 项目 `1848383` 的文件。核对 `mods/blockspaceprogram.pw.toml` 中的文件 ID、官方 CDN 地址和 SHA-512。不要用旧的 `--bsp-version` 切回 GitHub 下载源。 [同步 Prism 实例](README.md#同步-prism-实例)
- 维护者的 Prism 实例可以装自制模组的本地测试构建。本地构建不进清单，同步时也不覆盖 `mods/blockspaceprogram.pw.toml`。
- 升级自制模组的版本时单独开一个 PR。PR 中写明新版本里影响整合包的改动，例如新增或改名的配置项、数据包路径和 KubeJS 事件，并在整合包实例上复测受影响的功能。
- 整合包需要自制模组尚未发布的功能时，在 issue 的依赖中写明自制模组的 issue，等包含它的版本发布后再升级清单。

### 多语言

约定由 #4 定下，下面是已经确定的几条：

- 玩家可见的文本同时提供 `en_us` 和 `zh_cn`。`en_us` 是缺键时的回退语言，必须完整。
- KubeJS 的语言文件放在 `kubejs/assets/bsp_pack/lang/`，脚本自定义的键以 `bsp_pack.` 开头。
- 脚本发给玩家的消息和物品提示用 `Text.translatable('键')`，不写字面字符串。服务端脚本也一样。
- 整合包分发的 `options.txt`（如果有）不含 `lang:` 行。

### 许可证

- 本仓库使用 MPL-2.0。
- 加入模组前，从它的 JAR 中查许可证、运行端和是否自带 `zh_cn`，写进 README 的「模组构成」表。
- 不把第三方模组的 JAR、贴图或语言文件复制进仓库。汉化资源包这类译文，分发前先核对原模组的许可证（#4）。
- 整合包自带的贴图和音效须为原创，或者采用与 MPL-2.0 兼容的许可。

## 开发规范

### 分支与提交

- 从最新的 `main` 拉出 `codex/issue-<编号>-<英文短名>` 分支，一个 issue 对应一个分支和一个 PR。
- 提交信息和 PR 标题用中文，以动词开头概括改动，例如「将 CC:Tweaked 1.120.2 加入整合包清单」。
- 不提交 JAR、`.mrpack`，以及「不进仓库的内容」中列出的文件。

### 实现范围

- 只做 issue 中列出的任务，不顺手改无关的配置。
- issue 没写清的小细节，选最简单的方案，并在 PR 的「改动」中写明。
- 维护者已在 issue 的「决定」或「任务」中明确批准的变更，按结论实施。超出已批准范围时，增删模组、更换下载源、升级 Minecraft、NeoForge 或核心模组（自制模组、Sable、Create），以及改动会影响其他 issue 的脚本接口，都要先在 issue 中留言，确认后再实现。

### 验证

- 只改 `.packwizignore` 排除的文档时，检查链接，核对说明与清单、脚本是否一致。PR 的 CI 仍会重新生成索引、导出和校验整合包。 [构建与发布工作流](.github/workflows/release.yml)
- 改动清单、配置、导出脚本或其他随包分发的文件时，在仓库根目录运行下列命令。提交前核对索引差异。

```sh
mkdir -p dist
packwiz refresh
packwiz modrinth export --restrictDomains=false -o dist/BlockSpaceProgram.mrpack
python3 scripts/verify_mrpack.py dist/BlockSpaceProgram.mrpack
```

- 当前清单含 CurseForge CDN 地址。仅为 GitHub 分发和本地导入关闭导出时的域名限制，必须用校验脚本核对下载源、哈希、运行端和覆盖文件。不要把这个包上传到 Modrinth。将来选定 CurseForge 作为发布平台时，另用 `packwiz curseforge export` 导出。任何格式都不得把第三方 JAR 放进 `overrides/`。

影响游戏的改动还要在游戏内验证。

- 在全新的 Prism 实例中导入导出的 `.mrpack`，客户端能启动并进入世界，日志中没有缺失依赖或版本冲突的报错。
- 涉及服务端的改动在专用服上实测。运行端标为 `client` 的模组不能出现在服务端。
- 写明实测环境：整合包的版本或提交，以及 Minecraft、NeoForge 和相关模组的版本。
- 涉及存档的改动，须完整重启服务器后再核对一遍。
- 只检查过文件、没有进游戏看过的改动，在 PR 中注明「待复测」。

### PR 与 issue 更新

PR 正文使用以下结构：

```markdown
Closes #<编号>

## 改动

- 玩家可见的行为和主要实现方式

## 验收

- [x] 逐条照抄 issue 的验收项，写明实测结果和数值
- [ ] 未完成或未实测的项保持未勾选，并说明原因

## 验证

- 实测环境、场景和导出结果
```

- 创建 PR 后，在关联 issue 中勾选已完成的任务和已实测通过的验收项。追加或更新「验收记录」，写明实测环境、结果和 PR 链接。没有关联 issue 时省略 `Closes` 行和回填步骤。
- 不要自己合并 PR，由维护者合并。

### 文档

- 增删模组或改版本时，在同一个 PR 中更新 README 的「模组构成」表。
- 玩家可见的行为变化，同步更新 README 或 `docs/` 下的文档。新增的文档要在 README 中加上链接。

## 写作风格

issue、PR 和文档遵守以下风格。

- 用中文书写。代码标识符、文件路径、命令和 JSON 键用反引号。
- 用短句，一句只说一件事，不写空话和宣传语。
- 写具体的数值、版本和环境，例如「FTB Quests 2101.1.39」「Sable 2.0.6 专用服」。
- 推断和实测分开写，未验证的内容标明「尚未验证」。
- 链接放在段末，多个链接用「 · 」分隔。引用自制模组仓库的 issue 写全称，例如 `jxt159753/BlockSpaceProgram#20`。
- 引用第三方源码时，链接到固定的提交，不链接分支。
