# 发布整合包

## 发布前

1. 在 `pack.toml` 中填写整合包版本，例如 `0.2.0`。在 `CHANGELOG.md` 增加同名的二级标题 `## 0.2.0` 及更新内容。
2. 核对自制模组在 CurseForge 上的公开文件 ID，用 `python scripts/sync_prism.py --bsp-file-id <文件 ID>` 更新。需要升级时，按项目约定开版本升级 PR，重算索引，更新 README 的「模组构成」表，并复测受影响功能。 [自制模组文件](https://www.curseforge.com/minecraft/mc-mods/blockspaceprogram/files/all) · [项目约定](../AGENTS.md#与自制模组的边界)
3. 在仓库根目录运行下方命令。确认 `pack.toml` 和 `index.toml` 的哈希已更新，校验脚本列出的模组数量与清单一致。

```sh
packwiz refresh
packwiz modrinth export --restrictDomains=false -o BlockSpaceProgram-0.2.0.mrpack
python scripts/verify_mrpack.py BlockSpaceProgram-0.2.0.mrpack
```

当前清单含 CurseForge CDN，导出时关闭 Modrinth 网站的域名限制，用于 GitHub 分发和启动器本地导入。校验脚本只额外允许带 CurseForge 更新标识、且路径匹配文件 ID 和文件名的官方 CDN 地址，仍拒绝内嵌 JAR。

4. 在全新 Prism Launcher 或 Modrinth App 实例里导入该文件，启动游戏并连接按 README 新装的专用服。检查客户端和服务端日志中的依赖与版本错误。再用 HMCL 或 PCL2 导入同一文件并启动。
5. 按 issue 逐项验收，记录版本、启动器、运行端和结果。0.2.0 应有 20 个模组条目，专用服安装其中 11 个。新建生存存档，用合成得到的设施和模板发动机组装两级飞船，验证分级、6 km 入轨、再入、开伞、拆回与完整重启。单人存档另测时间加速。Windows 中文输入法、EntityCulling 遮挡和性能参考值按清单实测；未测项目保持未勾选。 [自制模组升级验收 #13](https://github.com/jxt159753/BlockSpaceProgram-Modpack/issues/13) · [0.2.0 内测验收 #14](https://github.com/jxt159753/BlockSpaceProgram-Modpack/issues/14)

## GitHub Release

PR 的 Actions 会构建可下载的 `modpack` 产物。维护者合并 PR 并完成验收后，在该提交打标签。标签版本须与 `pack.toml` 一致。

```sh
git switch main
git pull --ff-only
git tag -a v0.2.0 -m "BlockSpaceProgram 0.2.0 alpha"
git push origin v0.2.0
```

标签触发 GitHub Actions。工作流用 `packwiz modrinth export` 生成 `.mrpack`，检查每个下载地址、哈希、运行端及覆盖文件。通过后创建标题带 `alpha` 的 GitHub 预发行版，使用对应的更新日志，上传 `.mrpack` 和 `SHA256SUMS`。 [发布工作流](../.github/workflows/release.yml) · [GitHub Releases](https://github.com/jxt159753/BlockSpaceProgram-Modpack/releases)

从 Release 下载文件，使用 `sha256sum -c SHA256SUMS` 核对。Windows PowerShell 用 `Get-FileHash BlockSpaceProgram-0.2.0.mrpack -Algorithm SHA256`，与 `SHA256SUMS` 比对。

## 其他平台

0.2.0 内测版只发布到本仓库的 GitHub Release，不上传 Modrinth 或 CurseForge。当前含 CurseForge CDN 的 `.mrpack` 不符合 Modrinth 网站的上传域名要求。后续版本由维护者在发布前决定是否增加平台。选择 Modrinth 时，先调整下载源以符合其域名要求，再导出并选 `alpha`。增加上传步骤时，平台令牌放入仓库的 Actions secrets。各平台发布同一格式时，下载各平台文件并核对 SHA-256。选定 CurseForge 时，先验证非 CurseForge 文件的分发要求，再导出对应格式。 [Modrinth 整合包格式](https://support.modrinth.com/en/articles/8802351-modrinth-modpack-format-mrpack)
