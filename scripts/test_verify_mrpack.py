import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import zipfile

from verify_mrpack import verify


class VerifyMrpackTest(unittest.TestCase):
    def verify_mod(self, algorithm, digest):
        with TemporaryDirectory() as folder, zipfile.ZipFile(io.BytesIO(), "w") as archive:
            repo = Path(folder)
            (repo / "pack.toml").write_text('version = "0.2.0"\n[index]\nfile = "index.toml"\n[versions]\n')
            (repo / "index.toml").write_text('[[files]]\nfile = "mods/example.pw.toml"\nmetafile = true\n')
            (repo / "mods").mkdir()
            url = "https://cdn.modrinth.com/example.jar"
            (repo / "mods/example.pw.toml").write_text(
                'filename = "example.jar"\nside = "both"\n[download]\n'
                f'url = "{url}"\nhash-format = "{algorithm}"\nhash = "{digest}"\n')
            manifest = {
                "formatVersion": 1, "game": "minecraft", "versionId": "0.2.0", "dependencies": {},
                "files": [{"path": "mods/example.jar", "fileSize": 1, "downloads": [url],
                           "hashes": {"sha1": "a" * 40, "sha512": "b" * 128},
                           "env": {"client": "required", "server": "required"}}],
            }
            archive.writestr("modrinth.index.json", json.dumps(manifest))
            verify(archive, repo)

    def test_compares_the_selected_hash(self):
        for algorithm, digest in (("sha1", "a" * 40), ("sha512", "b" * 128)):
            with self.subTest(algorithm=algorithm):
                self.verify_mod(algorithm, digest)
                with self.assertRaisesRegex(ValueError, "哈希与清单不符"):
                    self.verify_mod(algorithm, "c" * len(digest))

    def test_rejects_a_source_algorithm_missing_from_the_export(self):
        with self.assertRaisesRegex(ValueError, "不支持的清单哈希算法"):
            self.verify_mod("sha256", "c" * 64)


if __name__ == "__main__":
    unittest.main()
