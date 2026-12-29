#!/usr/bin/env python3
"""核对 packwiz 导出的整合包与仓库清单。"""

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import tomllib
from urllib.parse import unquote, urlsplit
import zipfile


ALLOWED_HOSTS = {"cdn.modrinth.com", "github.com", "raw.githubusercontent.com", "gitlab.com"}
CURSEFORGE_DOWNLOAD_HOSTS = {"edge.forgecdn.net", "mediafilez.forgecdn.net"}
HASH_LENGTHS = {"sha1": 40, "sha512": 128}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load_toml(path):
    return tomllib.loads(path.read_text(encoding="utf-8"))


def verify(archive, repo):
    pack = load_toml(repo / "pack.toml")
    index = load_toml(repo / pack["index"]["file"])["files"]
    expected = {}
    overrides = {}
    for entry in index:
        path = entry["file"]
        if entry.get("metafile"):
            mod = load_toml(repo / path)
            target = PurePosixPath(path).with_name(mod["filename"]).as_posix()
            require(target not in expected, f"清单重复安装 {target}")
            expected[target] = mod
        else:
            overrides[f"overrides/{path}"] = entry["hash"]

    require(archive.testzip() is None, "整合包 CRC 校验失败")
    manifest = json.loads(archive.read("modrinth.index.json"))
    require(manifest["formatVersion"] == 1 and manifest["game"] == "minecraft", "整合包格式无效")
    require(manifest["versionId"] == pack["version"], "整合包版本与 pack.toml 不一致")
    require(manifest["dependencies"] == pack["versions"], "游戏或加载器版本与 pack.toml 不一致")

    entries = [item.filename for item in archive.infolist() if not item.is_dir()]
    require(not any(name.lower().endswith(".jar") for name in entries), "整合包内含 JAR")
    require(len(entries) == len(set(entries)), "整合包内含重复文件")
    require(set(entries) == overrides.keys() | {"modrinth.index.json"}, "整合包覆盖文件与索引不一致")
    for name, digest in overrides.items():
        require(hashlib.sha256(archive.read(name)).hexdigest() == digest, f"覆盖文件哈希不符：{name}")

    files = {entry["path"]: entry for entry in manifest["files"]}
    require(len(files) == len(manifest["files"]), "导出的模组路径有重复")
    require(files.keys() == expected.keys(), f"导出的模组与清单不一致：{sorted(files.keys() ^ expected.keys())}")
    for path, mod in expected.items():
        item = files[path]
        download = mod["download"]
        url = download.get("url")
        require(isinstance(url, str), f"清单须记录官方下载地址，不能把模组嵌入覆盖文件：{path}")
        host = urlsplit(url)
        curseforge = mod.get("update", {}).get("curseforge")
        if curseforge is not None:
            project_id, file_id = curseforge["project-id"], curseforge["file-id"]
            require(isinstance(project_id, int) and project_id > 0
                    and isinstance(file_id, int) and file_id > 0, f"CurseForge 标识无效：{path}")
            expected_path = f"/files/{file_id // 1000}/{file_id % 1000}/{mod['filename']}"
            require(host.scheme == "https" and host.netloc in CURSEFORGE_DOWNLOAD_HOSTS
                    and unquote(host.path) == expected_path and not host.query and not host.fragment,
                    f"下载地址与 CurseForge 文件不一致：{path}")
        else:
            require(host.scheme == "https" and host.netloc in ALLOWED_HOSTS, f"下载地址不在白名单：{path}")
        require([unquote(url)] == [unquote(value) for value in item["downloads"]], f"下载地址不符：{path}")
        require(item["fileSize"] > 0, f"模组大小无效：{path}")
        source_algo = download.get("hash-format")
        require(isinstance(source_algo, str) and source_algo in HASH_LENGTHS, f"不支持的清单哈希算法：{path}")
        for algo, length in HASH_LENGTHS.items():
            digest = item["hashes"].get(algo, "")
            require(isinstance(digest, str) and re.fullmatch(r"[0-9a-f]+", digest) and len(digest) == length,
                    f"{algo} 无效：{path}")
        require(item["hashes"][source_algo] == download["hash"], f"哈希与清单不符：{path}")
        side = mod["side"]
        require(side in {"both", "client", "server"}, f"模组运行端无效：{path}")
        mode = "optional" if mod.get("option", {}).get("optional") else "required"
        env = {end: mode if side in {"both", end} else "unsupported" for end in ("client", "server")}
        require(item["env"] == env, f"模组运行端与清单不一致：{path}")
    print(f"已验证 {len(files)} 个模组与 {len(overrides)} 个覆盖文件。")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mrpack", type=Path)
    args = parser.parse_args()
    try:
        with zipfile.ZipFile(args.mrpack) as archive:
            verify(archive, Path(__file__).resolve().parents[1])
    except (ValueError, KeyError, OSError, zipfile.BadZipFile) as error:
        parser.exit(1, f"整合包校验失败：{error}\n")
