"""Extract an HONOR theme and its embedded icons archive without overwriting files."""
import argparse
import io
import json
import tempfile
from pathlib import Path
from zipfile import ZipFile


def extract(archive, root, nested=False):
    entries = []
    seen = set()
    for item in archive.infolist():
        name = item.filename
        parts = name.rstrip("/").split("/")
        if ("\\" in name or any(p in ("", ".", "..") for p in parts)
                or name.casefold() in seen):
            raise ValueError(f"Unsafe or duplicate ZIP entry: {name!r}")
        seen.add(name.casefold())
        data = archive.read(item)  # Also validates CRC.
        entries.append([name, list(item.date_time), item.compress_type,
                        item.external_attr, item.create_system])
        path = root.joinpath(*parts)
        if item.is_dir():
            path.mkdir(parents=True, exist_ok=True)
        elif name == "icons" and not nested:
            path.mkdir()
            with ZipFile(io.BytesIO(data)) as icons:
                icon_entries = extract(icons, path, nested=True)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as output:
                output.write(data)
    if nested:
        return entries
    if "icons" not in archive.namelist() or "description.xml" not in archive.namelist():
        raise ValueError("Expected description.xml and an embedded icons ZIP")
    return {"theme": entries, "icons": icon_entries}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", nargs="?", type=Path, default=Path("Teyvat_Elements.hnt"))
    parser.add_argument("-o", "--output", type=Path, default=Path("theme"))
    args = parser.parse_args()
    target = args.output
    metadata = target.with_name(target.name + ".zip.json")
    if any(p.exists() or p.is_symlink() for p in (target, metadata)):
        parser.error("Destination already exists. Choose a new directory with -o.")
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        root = Path(tmp) / "theme"
        root.mkdir()
        with ZipFile(args.archive) as archive:
            layout = extract(archive, root)
        with metadata.open("x", encoding="utf-8") as out:
            json.dump(layout, out, ensure_ascii=False)
            out.write("\n")
        root.rename(target)


if __name__ == "__main__":
    main()
