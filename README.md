# Teyvat Elements Theme

[Русская версия](#русская-версия)

Teyvat Elements is a theme for HONOR phones inspired by the seven elements of Teyvat in *Genshin Impact*. Each icon pairs the app’s familiar colors with an elemental palette. Ginkgo leaves and elemental symbols tie the set together.

**[Download the theme](https://github.com/victoria-bax/teyvat-elements-theme/raw/refs/heads/main/Teyvat_Elements.hnt)** · [Browse PNG icons](./theme/icons/)

<a href="./preview.jpg"><img src="./preview.jpg" width="320" alt="Teyvat Elements icon preview"></a>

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

See [package_mapping.txt](./package_mapping.txt) for the app package mapping. Only files under `theme/` go into the HNT.

## Version history

To download an earlier version, select a tag below, open `Teyvat_Elements.hnt`, and click **Download raw file**.

| Version | Changes |
| --- | --- |
| [v07](https://github.com/victoria-bax/teyvat-elements-theme/tree/v07) | Added amber Control Centre toggles and notification actions. Tested on MagicOS 11. |
| [v06](https://github.com/victoria-bax/teyvat-elements-theme/tree/v06) | Matched each icon’s elemental palette to the app’s colors and added ginkgo leaves and motifs from all seven elements. |
| [v05](https://github.com/victoria-bax/teyvat-elements-theme/tree/v05) | Expanded the collection to 407 app and system icons and added home screen and lock screen wallpapers. |
| [v04](https://github.com/victoria-bax/teyvat-elements-theme/tree/v04) | Updated the icons and theme preview. |
| [v03](https://github.com/victoria-bax/teyvat-elements-theme/tree/v03) | Expanded the icon set and added individual PNG files. |
| [v02](https://github.com/victoria-bax/teyvat-elements-theme/tree/v02) | Introduced color palettes for all seven elements. |
| [v01](https://github.com/victoria-bax/teyvat-elements-theme/tree/v01) | Geo Zhongli Test debuted with five Geo-inspired icons. |

## Fan project and artwork

Teyvat Elements Theme is an unofficial fan project. It is not affiliated with or endorsed by miHoYo, HoYoverse, or HONOR. **All artwork created for this theme is AI-generated.**

All rights to *Genshin Impact*, its characters, names, symbols, and original artwork remain with miHoYo, HoYoverse (COGNOSPHERE), and their respective rights holders. Other trademarks and app logos belong to their respective owners. I claim no ownership of any of these works or marks.

---

## Русская версия

Тема для HONOR с иконками в цветах семи стихий Тейвата из Genshin Impact. В набор входят значки для системных приложений, Telegram, Chrome и ChatGPT.

**[Скачать актуальную тему](https://github.com/victoria-bax/teyvat-elements-theme/raw/refs/heads/main/Teyvat_Elements.hnt)** · [Иконки в PNG](./theme/icons/)

### История версий

В каждой версии файл называется `Teyvat_Elements.hnt`. Чтобы скачать предыдущую сборку, открой нужный тег в таблице и выбери файл темы. На странице файла нажми **Download raw file**.

| Версия | Изменения |
| --- | --- |
| [v07](https://github.com/victoria-bax/teyvat-elements-theme/tree/v07) | Добавлены янтарные переключатели центра управления и значки действий в уведомлениях. Проверено на MagicOS 11. |
| [v06](https://github.com/victoria-bax/teyvat-elements-theme/tree/v06) | Палитры подобраны по цветам приложений. Добавлены листья гинкго и мотивы семи стихий. |
| [v05](https://github.com/victoria-bax/teyvat-elements-theme/tree/v05) | 407 иконок приложений и системных компонентов, обои для рабочего стола и экрана блокировки. |
| [v04](https://github.com/victoria-bax/teyvat-elements-theme/tree/v04) | Обновлены иконки и превью. |
| [v03](https://github.com/victoria-bax/teyvat-elements-theme/tree/v03) | Расширен набор иконок. |
| [v02](https://github.com/victoria-bax/teyvat-elements-theme/tree/v02) | Появились палитры всех семи стихий. |
| [v01](https://github.com/victoria-bax/teyvat-elements-theme/tree/v01) | Geo Zhongli Test — первые пять иконок в стиле Гео. |

### Сборка и распаковка

Для сборки запусти `python3 build.py` из корня репозитория. Скрипт заменит `Teyvat_Elements.hnt`. Для распаковки в новую папку используй `python3 unpack.py -o extracted`. Иконки для сборки находятся в `theme/icons/`.

### Фанатский проект и права на изображения

Teyvat Elements Theme — неофициальная фанатская тема. Проект не связан с miHoYo, HoYoverse или HONOR и не получил их официального одобрения. **Все иллюстрации для темы сгенерированы с помощью ИИ.**

Все права на *Genshin Impact*, персонажей, названия, символику и оригинальные иллюстрации игры принадлежат miHoYo, HoYoverse (COGNOSPHERE) и другим соответствующим правообладателям. Права на остальные товарные знаки и логотипы приложений принадлежат их владельцам. Я не претендую на права на эти произведения и товарные знаки.
