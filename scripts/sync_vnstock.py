"""Run from the repository root after adding beta-X.Y.Z/ or vX.Y.Z/."""
import json
import re
import subprocess
from datetime import datetime
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

APP = Path("apps/vnstock-watch")
LATEST = APP / "amazfit-balance-3.zip"
INDEX = Path("index.json")


def read_version(path):
    with ZipFile(path) as package:
        versions = []
        for part, entry in (("device.zip", "app.bin"), ("app-side.zip", "app-side.js")):
            with ZipFile(BytesIO(package.read(part))) as component:
                if not component.getinfo(entry).file_size or component.testzip() is not None:
                    raise ValueError(f"{path}: corrupt {part}")
                app = json.loads(component.read("app.json"))["app"]
                if app["appId"] != 1099231:
                    raise ValueError(f"{path}: unexpected app ID in {part}")
                versions.append(app["version"])
    if versions[0] != versions[1]:
        raise ValueError(f"{path}: phone and watch versions differ")
    return versions[0]["code"], versions[0]["name"]


def release_info(path):
    code, name = read_version(path)
    folder = path.parent.name
    if not re.fullmatch(r"\d+\.\d+\.\d+", name) or folder not in {
        f"beta-{name}", f"v{name}", f"release-{name}", name
    }:
        raise ValueError(f"{path}: expected beta-{name}/ or v{name}/")
    return code, name, path


def main():
    # Zepp's build code orders releases, including rebuilds and beta promotions.
    builds = sorted(release_info(p) for p in APP.glob(f"*/{LATEST.name}"))
    code, version, source = builds[-1]
    if len(builds) > 1 and builds[-2][0] == code:
        raise ValueError(f"Multiple VNStock packages with version code {code}")
    if LATEST.exists() and read_version(LATEST)[0] > code:
        raise ValueError("Refusing to downgrade the current package")

    label = version + (" Beta" if source.parent.name.startswith("beta-") else "")
    timestamp = subprocess.check_output(
        ["git", "log", "-1", "--format=%aI", "--", str(source)], text=True
    ).strip()
    if not timestamp:
        raise ValueError(f"Commit {source} before syncing the release date")
    updated = datetime.fromisoformat(timestamp).strftime("%d/%m/%Y %H:%M")
    index = json.loads(INDEX.read_text(encoding="utf-8"))
    index[str(LATEST)].update(version=label, updated=updated)

    changes = {}
    for readme in (Path("README.md"), APP / "README.md"):
        text = readme.read_text(encoding="utf-8")
        changes[readme], count = re.subn(
            r"<!-- vnstock -->.*?<!-- /vnstock -->",
            f"<!-- vnstock -->{label}<!-- /vnstock -->",
            text,
        )
        if count != 1:
            raise ValueError(f"{readme}: expected one VNStock version marker")

    # The QR encodes this permanent path. Never copy a version-specific PNG.
    LATEST.write_bytes(source.read_bytes())
    INDEX.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for readme, text in changes.items():
        readme.write_text(text, encoding="utf-8")
    print(f"VNStock {label} (code {code}) from {source}")


if __name__ == "__main__":
    main()
