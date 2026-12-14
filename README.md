# Teyvat Elements

Тема для HONOR с иконками в цветах семи стихий Тейвата из Genshin Impact. В набор входят значки для системных приложений, Telegram, Chrome и ChatGPT.

**[Скачать актуальную тему](https://github.com/victoria-bax/teyvat-elements/raw/refs/heads/main/Teyvat_Elements.hnt)**

<a href="./preview.jpg"><img src="./preview.jpg" width="320" alt="Превью иконок Teyvat Elements"></a>

## История версий

В каждой версии файл называется `Teyvat_Elements.hnt`. Чтобы скачать предыдущую сборку, открой нужный тег в таблице и выбери файл темы. На странице файла нажми **Download raw file**.

| Версия | Изменения |
| --- | --- |
| [v06](https://github.com/victoria-bax/teyvat-elements/tree/v06) | Палитры подобраны по цветам приложений. Добавлены листья гинкго и мотивы семи стихий. |
| [v05](https://github.com/victoria-bax/teyvat-elements/tree/v05) | 407 иконок приложений и системных компонентов, обои для рабочего стола и экрана блокировки. |
| [v04](https://github.com/victoria-bax/teyvat-elements/tree/v04) | Обновлены иконки и превью. |
| [v03](https://github.com/victoria-bax/teyvat-elements/tree/v03) | Расширен набор иконок. |
| [v02](https://github.com/victoria-bax/teyvat-elements/tree/v02) | Появились палитры всех семи стихий. |
| [v01](https://github.com/victoria-bax/teyvat-elements/tree/v01) | Geo Zhongli Test — первые пять иконок в стиле Гео. |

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
