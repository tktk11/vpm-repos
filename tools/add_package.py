"""Unityパッケージの1コミットをzipにして、VPMの一覧(index.json)に足す。

使い方: python tools/add_package.py <パッケージのgitフォルダ> [コミット。省略時はHEAD]
バージョンは、そのコミットの package.json から読む。一度足したバージョンは上書きしない。
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE_URL = "https://raw.githubusercontent.com/tktk11/vpm-repos/main"


def git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], check=True, stdout=subprocess.PIPE).stdout


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    repo = sys.argv[1]
    commit = sys.argv[2] if len(sys.argv) == 3 else "HEAD"

    package = json.loads(git(repo, "show", f"{commit}:package.json").decode("utf-8-sig"))
    name, version = package["name"], package["version"]

    index_path = ROOT / "index.json"
    index = json.loads(index_path.read_text(encoding="utf-8"))
    versions = index["packages"].setdefault(name, {"versions": {}})["versions"]
    if version in versions:
        sys.exit(f"{name} {version} は登録済みです。package.json の version を上げてください。")

    # コミット済みのファイルだけを入れる。.gitignore は配布に要らない
    data = git(repo, "-c", "core.autocrlf=false", "archive", "--format=zip", commit, "--", ".", ":(exclude).gitignore")
    zip_path = ROOT / "packages" / f"{name}-{version}.zip"
    zip_path.parent.mkdir(exist_ok=True)
    zip_path.write_bytes(data)

    package["url"] = f"{BASE_URL}/packages/{zip_path.name}"
    package["repo"] = index["url"]
    package["zipSHA256"] = hashlib.sha256(data).hexdigest()
    versions[version] = package
    index_path.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{name} {version}: {len(data)} bytes")


if __name__ == "__main__":
    main()
