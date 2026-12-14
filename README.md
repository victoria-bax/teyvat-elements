# Teyvat Elements

An HONOR icon theme inspired by Genshin Impact.

[Download this build](./Teyvat_Elements.hnt)

## Build and unpack

Run these commands from the repository root on macOS with Python 3.9 or later. Both scripts use only the standard library.

```sh
# Build a separate copy and compare it with the checked-in theme.
python3 build.py -o /tmp/Teyvat-rebuilt.hnt
cmp Teyvat_Elements.hnt /tmp/Teyvat-rebuilt.hnt

# Inspect the original in a new directory.
python3 unpack.py Teyvat_Elements.hnt -o extracted
python3 build.py extracted -o /tmp/Teyvat-roundtrip.hnt
```

Edit the files in [theme/](./theme/) and run `python3 build.py` to replace `Teyvat_Elements.hnt`. The builder packs [theme/icons/](./theme/icons/) into the embedded ZIP named `icons`. It includes the XML, previews, lock screen and any other components from the same source tree.

`python3 unpack.py` defaults to `theme/` and refuses to overwrite an existing destination. The companion file `theme.zip.json` records ZIP entry order, timestamps, compression methods and attributes for both archives. Keep it beside the source directory to reproduce the original layout. Compression libraries can produce different bytes on other systems.

The separate [icons/](./icons/) collection uses app names for browsing. Only files under `theme/` go into the HNT.
