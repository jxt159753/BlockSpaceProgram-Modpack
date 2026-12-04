#!/usr/bin/env python3
"""同步 Prism Launcher 实例，或更新自制模组的公开版本。"""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from urllib.request import Request, urlopen
from urllib.parse import unquote, urlsplit
import zipfile

import tomlkit
from tomlkit.exceptions import ParseError


BSP_FILE = "blockspaceprogram.pw.toml"
BSP_REPO = "jxt159753/BlockSpaceProgram"
BSP_CURSEFORGE_PROJECT = 1848383
CURSEFORGE_DOWNLOAD_HOSTS = {"edge.forgecdn.net", "mediafilez.forgecdn.net"}
SKIP_DIRS = {
    "saves", "screenshots", "logs", "crash-reports", ".mixin.out", ".sable",
    "blockspaceprogram", "downloads", "fancymenu_data", "local",
}
SKIP_FILES = {
    "options.txt", "usercache.json", "usernamecache.json", "instance.cfg",
    "mmc-pack.json", ".packignore", "icon.png", "sodium-fingerprint.json",
    "sodium-options.json", "iris.properties", "iris-excluded.json",
    "mousetweaks.cfg", "user_variables.db", "web_server.json",
}


def game_directory(instance):
    candidates = [instance, instance / "minecraft", instance / ".minecraft"]
    for candidate in candidates:
        if (candidate / "mods" / ".index").is_dir():
            return candidate
    raise ValueError(f"找不到 Prism 的 mods/.index/：{instance}")


def managed_by_prism(metadata):
    return any(source in metadata.get("update", {}) for source in ("modrinth", "curseforge"))


def strip_prism_keys(value):
    if isinstance(value, dict):
        for key in list(value):
            if key.startswith("x-prismlauncher-"):
                del value[key]
            else:
                strip_prism_keys(value[key])
    elif isinstance(value, list):
        for item in value:
            strip_prism_keys(item)


def jar_side(jar):
    try:
        with zipfile.ZipFile(jar) as archive:
            metadata = tomllib.loads(archive.read("META-INF/neoforge.mods.toml").decode("utf-8"))
    except (OSError, KeyError, ValueError, zipfile.BadZipFile):
        return None

    mods = metadata.get("mods", [])
    if mods and all(str(mod.get("clientSideOnly")).lower() == "true" for mod in mods):
        return "client"
    sides = {
        dependency["side"].lower()
        for dependencies in metadata.get("dependencies", {}).values()
        for dependency in dependencies
        if dependency.get("type") == "required"
        and dependency.get("side", "").lower() in {"client", "server", "both"}
    }
    return next(iter(sides)) if len(sides) == 1 else None


def sync_mods(game, repo, changes):
    old = {
        path.name: tomlkit.parse(path.read_text(encoding="utf-8"))
        for path in (repo / "mods").glob("*.pw.toml")
    }
    seen = set()
    prism_mods = game / "mods"
    for source in sorted((prism_mods / ".index").glob("*.pw.toml")):
        previous = old.get(source.name)
        if source.is_symlink() or source.name == BSP_FILE:
            continue
        if previous is not None and not managed_by_prism(previous):
            continue

        metadata = tomlkit.parse(source.read_text(encoding="utf-8"))
        filename = metadata["filename"]
        if not isinstance(filename, str) or any(char in filename for char in "/\\:"):
            raise ValueError(f"无效的模组文件名：{source}")
        if filename.lower().endswith(".disabled") or filename.lower().startswith("blockspaceprogram-"):
            continue
        if not filename.lower().endswith(".jar"):
            raise ValueError(f"不是 JAR 文件名：{source}")
        jar = prism_mods / filename
        if not jar.is_file():
            if not jar.with_name(filename + ".disabled").is_file():
                print(f"跳过 {source.name}。实例中找不到 {filename}。")
            continue

        seen.add(source.name)
        strip_prism_keys(metadata)
        if previous is not None:
            metadata["side"] = previous.get("side", "both")
            if "option" in previous:
                metadata["option"] = previous["option"]
        else:
            side = jar_side(jar)
            if side is None:
                print(f"待核对 {source.name} 的运行端。JAR 的依赖声明不足以判定，暂用 both。")
            metadata["side"] = side or "both"
        changes[repo / "mods" / source.name] = tomlkit.dumps(metadata).encode("utf-8")

    for name, metadata in sorted(old.items()):
        if name != BSP_FILE and name not in seen and managed_by_prism(metadata):
            print(f"实例未启用 mods/{name}。请复核是否应删除。")


def same_config(path, data, default):
    try:
        if path.suffix.lower() == ".toml":
            return tomllib.loads(data.decode("utf-8-sig")) == tomllib.loads(default.decode("utf-8-sig"))
        if path.suffix.lower() == ".json":
            return json.loads(data) == json.loads(default)
    except ValueError:
        pass
    return data.replace(b"\r\n", b"\n") == default.replace(b"\r\n", b"\n")


def sync_config(game, repo, defaults, changes):
    config = game / "config"
    if not config.is_dir() or config.is_symlink():
        return
    if defaults is None:
        print("未提供默认配置目录。提交前请逐个核对导入的配置，只保留有理由的非默认值。")

    for root, directories, files in os.walk(config):
        root = Path(root)
        directories[:] = sorted(
            name for name in directories
            if name.lower() not in SKIP_DIRS and not (root / name).is_symlink()
        )
        for name in sorted(files):
            source = root / name
            if name.lower() in SKIP_FILES or source.suffix.lower() in {".bak", ".jar"} or source.is_symlink():
                continue
            relative = source.relative_to(config)
            target = repo / "config" / relative
            content = source.read_bytes()
            if defaults is not None:
                baseline = defaults / relative
                if baseline.is_file() and same_config(relative, content, baseline.read_bytes()):
                    if target.is_file():
                        print(f"config/{relative.as_posix()} 在实例中已恢复默认。请复核是否删除仓库中的覆盖文件。")
                    continue
            changes[target] = content


def download_open(url):
    return urlopen(Request(url, headers={"User-Agent": "BlockSpaceProgram-Modpack sync_prism"}), timeout=60)


def upgrade_bsp(repo, version, changes):
    path = repo / "mods" / BSP_FILE
    manifest = tomlkit.parse(path.read_text(encoding="utf-8"))
    if "curseforge" in manifest.get("update", {}):
        raise ValueError("自制模组已改用 CurseForge，请使用 --bsp-file-id 指定发布文件，避免改回 GitHub。")
    version = version.removeprefix("v")
    if re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version) is None:
        raise ValueError("自制模组版本应为 0.3.0 或 v0.3.0 这样的发布版本号。")
    tag = f"v{version}"
    filename = f"blockspaceprogram-{version}.jar"
    with download_open(f"https://api.github.com/repos/{BSP_REPO}/releases/tags/{tag}") as response:
        release = json.load(response)
    url = f"https://github.com/{BSP_REPO}/releases/download/{tag}/{filename}"
    asset = next((item for item in release["assets"] if item["browser_download_url"] == url), None)
    if release["draft"] or release["tag_name"] != tag or asset is None:
        raise ValueError(f"{tag} 没有公开的 {filename}。")

    sha256 = hashlib.sha256()
    sha512 = hashlib.sha512()
    with download_open(url) as response, tempfile.TemporaryFile() as jar:
        while chunk := response.read(1024 * 1024):
            sha256.update(chunk)
            sha512.update(chunk)
            jar.write(chunk)
        with zipfile.ZipFile(jar) as archive:
            metadata = tomllib.loads(archive.read("META-INF/neoforge.mods.toml").decode("utf-8"))
            if not any(mod["modId"] == "blockspaceprogram" for mod in metadata["mods"]):
                raise ValueError(f"{filename} 中找不到 blockspaceprogram 模组。")
    if asset.get("digest") and asset["digest"] != f"sha256:{sha256.hexdigest()}":
        raise ValueError(f"{filename} 的 SHA-256 与 GitHub Release 不一致。")

    manifest["filename"] = filename
    manifest["download"]["url"] = url
    manifest["download"]["hash-format"] = "sha512"
    manifest["download"]["hash"] = sha512.hexdigest()
    changes[path] = tomlkit.dumps(manifest).encode("utf-8")


def upgrade_bsp_curseforge(repo, file_id, changes):
    url = f"https://www.curseforge.com/api/v1/mods/{BSP_CURSEFORGE_PROJECT}/files/{file_id}/download"
    sha512 = hashlib.sha512()
    with download_open(url) as response, tempfile.TemporaryFile() as jar:
        download_url = response.geturl()
        source = urlsplit(download_url)
        filename = unquote(source.path.rsplit("/", 1)[-1])
        expected_path = f"/files/{file_id // 1000}/{file_id % 1000}/{filename}"
        if (source.scheme != "https" or source.netloc not in CURSEFORGE_DOWNLOAD_HOSTS
                or unquote(source.path) != expected_path or source.query or source.fragment
                or re.fullmatch(r"blockspaceprogram-[0-9]+\.[0-9]+\.[0-9]+\.jar", filename) is None):
            raise ValueError("CurseForge 未返回自制模组的官方下载文件。")
        while chunk := response.read(1024 * 1024):
            sha512.update(chunk)
            jar.write(chunk)
        with zipfile.ZipFile(jar) as archive:
            metadata = tomllib.loads(archive.read("META-INF/neoforge.mods.toml").decode("utf-8"))
            mod = next((mod for mod in metadata["mods"] if mod["modId"] == "blockspaceprogram"), None)
            if mod is None or filename != f"blockspaceprogram-{mod['version']}.jar":
                raise ValueError("CurseForge 文件中的自制模组标识或版本与文件名不一致。")

    path = repo / "mods" / BSP_FILE
    manifest = tomlkit.parse(path.read_text(encoding="utf-8"))
    manifest["filename"] = filename
    manifest["download"] = {"url": download_url, "hash-format": "sha512", "hash": sha512.hexdigest()}
    manifest["update"] = {"curseforge": {"project-id": BSP_CURSEFORGE_PROJECT, "file-id": file_id}}
    changes[path] = tomlkit.dumps(manifest).encode("utf-8")


def apply_changes(repo, packwiz, changes):
    previous = {}
    try:
        for path, content in changes.items():
            before = path.read_bytes() if path.exists() else None
            if before == content:
                continue
            previous[path] = before
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)

        for path in (repo / "pack.toml", repo / "index.toml"):
            previous[path] = path.read_bytes()
        subprocess.run([packwiz, "refresh"], cwd=repo, check=True)
    except (OSError, subprocess.CalledProcessError, KeyboardInterrupt):
        for path, before in previous.items():
            if before is None:
                path.unlink(missing_ok=True)
            else:
                path.write_bytes(before)
        raise

    for path in sorted(previous.keys() & changes.keys()):
        print(f"已更新 {path.relative_to(repo).as_posix()}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("instance", nargs="?", type=Path, help="Prism 实例目录或其中的游戏目录")
    parser.add_argument("--defaults", type=Path, help="同版本全新实例生成的 config 目录")
    parser.add_argument("--bsp-version", help="更新到指定的自制模组 GitHub Release 版本")
    parser.add_argument("--bsp-file-id", type=int, help="更新到指定的自制模组 CurseForge 文件 ID")
    parser.add_argument("--packwiz", default="packwiz", help="packwiz 可执行文件的路径")
    args = parser.parse_args()
    if sum((bool(args.instance), bool(args.bsp_version), args.bsp_file_id is not None)) != 1:
        parser.error("请指定 Prism 实例目录、--bsp-version 或 --bsp-file-id，三种操作单独运行。")
    if args.bsp_file_id is not None and args.bsp_file_id <= 0:
        parser.error("--bsp-file-id 必须为正整数。")
    if args.defaults and (not args.instance or not args.defaults.is_dir()):
        parser.error("--defaults 需要与实例目录一起使用，并指向存在的 config 目录。")
    packwiz = shutil.which(args.packwiz)
    if packwiz is None:
        parser.error("找不到 packwiz。请将它加入 PATH 或使用 --packwiz 指定路径。")

    repo = Path(__file__).resolve().parents[1]
    changes = {}
    try:
        if args.bsp_file_id is not None:
            upgrade_bsp_curseforge(repo, args.bsp_file_id, changes)
        elif args.bsp_version:
            upgrade_bsp(repo, args.bsp_version, changes)
        else:
            game = game_directory(args.instance.resolve())
            sync_mods(game, repo, changes)
            sync_config(game, repo, args.defaults, changes)
        apply_changes(repo, Path(packwiz).resolve(), changes)
    except (OSError, ValueError, KeyError, ParseError, zipfile.BadZipFile, subprocess.CalledProcessError) as error:
        print(f"同步失败：{error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
