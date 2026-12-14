"""Build an HONOR theme from extracted files using the original ZIP layout."""
import argparse
import io
import json
import tempfile
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


def pack(files, layout):
    buffer = io.BytesIO()
    with ZipFile(buffer, "w") as archive:
        for name, date, method, attributes, system in layout:
            if name.endswith("/"):
                if not any(path.startswith(name) for path in files):
                    continue
                data = b""
            elif name in files:
                data = files.pop(name)
            else:
                continue
            item = ZipInfo(name, tuple(date))
            item.external_attr = attributes
            item.create_system = system
            archive.writestr(item, data, compress_type=method, compresslevel=6)
        for name, data in sorted(files.items()):
            archive.writestr(ZipInfo(name), data, compress_type=ZIP_DEFLATED, compresslevel=6)
    return buffer.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", type=Path, default=Path("theme"))
    parser.add_argument("-o", "--output", type=Path, default=Path("Teyvat_Elements.hnt"))
    args = parser.parse_args()
    root = args.source
    if root.resolve() in args.output.resolve().parents:
        parser.error("Choose an output outside the source directory.")
    metadata = root.with_name(root.name + ".zip.json")
    layout = json.loads(metadata.read_text(encoding="utf-8")) if metadata.exists() else {}
    theme, icons = {}, {}
    for path in root.rglob("*"):
        if path.is_symlink():
            parser.error(f"Unexpected symlink: {path}")
        if not path.is_file() or path.name == ".DS_Store" or path.name.startswith("._"):
            continue
        relative = path.relative_to(root)
        if relative.parts[0] == "icons":
            icons[relative.relative_to("icons").as_posix()] = path.read_bytes()
        else:
            theme[relative.as_posix()] = path.read_bytes()
    if not icons or "description.xml" not in theme:
        parser.error("Expected description.xml and a non-empty icons/ directory.")
    theme["icons"] = pack(icons, layout.get("icons", []))
    data = pack(theme, layout.get("theme", []))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=args.output.parent) as tmp:
        result = Path(tmp) / "theme.hnt"
        result.write_bytes(data)
        result.replace(args.output)


if __name__ == "__main__":
    main()
