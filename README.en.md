<div align="center">

<img src="./documentation/samples/31fix.svg" alt="Logo Image">

<a href="README.md">
  <img src="https://img.shields.io/badge/语言-中文-blue?style=for-the-badge&logo=immersivetranslate&logoColor=white" alt="中文版本">
</a>
<a href="#">
  <img src="https://img.shields.io/badge/Language-English-red?style=for-the-badge&logo=immersivetranslate&logoColor=white" alt="English Version">
</a>
<a href="README.zh.hant.md">
  <img src="https://img.shields.io/badge/語言-繁體中文-green?style=for-the-badge&logo=immersivetranslate&logoColor=white" alt="繁體中文版本">
</a>
<a href="README.ja.md">
  <img src="https://img.shields.io/badge/言語-日本語-orange?style=for-the-badge&logo=immersivetranslate&logoColor=white" alt="日本語版本">
</a>

<h1>Plangothic Project</h1>
<img src="https://api.visitorbadge.io/api/visitors?path=Fitzgerald-Porthmouth-Koenigsegg.Plangothic_Project&countColor=%234ecdc4" alt="Github Visitors">
<a href="https://github.com/Fitzgerald-Porthmouth-Koenigsegg/Plangothic_Project/stargazers">
  <img src="https://img.shields.io/github/stars/Fitzgerald-Porthmouth-Koenigsegg/Plangothic_Project?style=for-the-badge&color=yellow" alt="GitHub Stars">
</a>
<a href="https://github.com/Fitzgerald-Porthmouth-Koenigsegg/Plangothic_Project/forks">
  <img src="https://img.shields.io/github/forks/Fitzgerald-Porthmouth-Koenigsegg/Plangothic_Project?style=for-the-badge&color=8a2be2" alt="GitHub Forks">
</a>
<a href="https://github.com/Fitzgerald-Porthmouth-Koenigsegg/Plangothic_Project/issues">
  <img src="https://img.shields.io/github/issues-raw/Fitzgerald-Porthmouth-Koenigsegg/Plangothic_Project?style=for-the-badge&label=Issues&color=orange" alt="Github Issues">
</a>
<br/>

<a href="https://github.com/Fitzgerald-Porthmouth-Koenigsegg/Plangothic_Project/releases/latest">
  <img src="https://img.shields.io/github/downloads/Fitzgerald-Porthmouth-Koenigsegg/Plangothic-Project/total?style=for-the-badge&logo=abdownloadmanager&logoColor=fff" alt="Github Downloads">
</a>
<a href="https://github.com/Fitzgerald-Porthmouth-Koenigsegg/Plangothic_Project/releases/latest">
  <img src="https://img.shields.io/github/v/release/Fitzgerald-Porthmouth-Koenigsegg/Plangothic-Project?style=for-the-badge&color=brightgreen&logo=github" alt="Version">
</a>
<a href="https://github.com/Fitzgerald-Porthmouth-Koenigsegg/Plangothic_Project/actions">
  <img src="https://img.shields.io/github/actions/workflow/status/Fitzgerald-Porthmouth-Koenigsegg/Plangothic-Project/deploy-build-fonts.yml?style=for-the-badge&logo=condaforge" alt="Github Action">
</a>

<a href="https://github.com/Fitzgerald-Porthmouth-Koenigsegg/Plangothic_Project/commits">
  <img src="https://img.shields.io/github/last-commit/Fitzgerald-Porthmouth-Koenigsegg/Plangothic-Project?style=for-the-badge&logo=git&logoColor=fff" alt="Last Commit">
</a>
<a href="https://github.com/Fitzgerald-Porthmouth-Koenigsegg/Plangothic_Project/commits">
  <img src="https://img.shields.io/github/commit-activity/m/Fitzgerald-Porthmouth-Koenigsegg/Plangothic-Project?style=for-the-badge&logo=githubactions&logoColor=fff" alt="Commit Activity">
</a>
<br/>

<a href="https://github.com/Fitzgerald-Porthmouth-Koenigsegg/Plangothic_Project/blob/main/LICENSE-OFL.txt">
  <img src="https://img.shields.io/static/v1?style=for-the-badge&message=SIL%20Open%20Font%20License&color=critical&logo=creativecommons" alt="OFL LICENSE">
</a>
<a href="https://github.com/Fitzgerald-Porthmouth-Koenigsegg/Plangothic_Project/blob/main/LICENSE-MIT.txt">
  <img src="https://img.shields.io/static/v1?style=for-the-badge&message=MIT%20License&color=green&logo=opensourceinitiative" alt="MIT LICENSE">
</a>
</div>

## Overview

Started in June 2020 as part of the Planiverse font family, the **Plangothic Project** (Chinese: 遍黑体项目) builds on [Source Han Sans](https://github.com/adobe-fonts/source-han-sans) to supplement missing glyphs in the CJK Unified Ideographs extension blocks using Mainland Chinese glyph forms.

- **Coverage**: Supports all ideographs in CJK Unified Ideographs Extensions B through J, plus a small number of characters in the basic block, Extension A, and other blocks.
- **Intended use**: Designed as a fallback/companion font for Source Han Sans to display rare ideographs.

## Quick Start

### 1. Download and Choose an Edition

Download the latest release from the [Releases page](https://github.com/Fitzgerald-Porthmouth-Koenigsegg/Plangothic_Project/releases/latest):

| Edition | Contents | Best For |
| :--- | :--- | :--- |
| **Static** (Recommended) | Two separate TTF files (P1, P2) + one TTC collection | Most desktop and everyday users |
| **Individual TTFs** | Standalone P1 / P2 TTF files from Static | Downloading only the file you need |
| **OTF** | OpenType font files + TTC/OTC file | OTF preference or professional typesetting |
| **Web** | WOFF2 web font files | Website embedding |
| **Super** | All formats combined (large package) | Getting every format in one download |

> `.zip` and `.7z` archives contain identical files and differ only in compression: `.zip` is natively supported by most OSes, while `.7z` is smaller and may require third-party extraction software.

### 2. Installation & Basic Setup

#### Windows (Install + Global Font Fallback)

1. **Install fonts**: Download the two separate TTF files (or the single TTC file), right-click each file, and select **"Install for all users"** (requires administrator privileges).
2. **Configure global fallback**: Double-click `registry/Plangothic-Install.reg` in this repository (requires administrator privileges) so Windows automatically falls back to Plangothic for rare characters.
3. **Apply changes**: Sign out of Windows and sign back in.
4. **Uninstall**: Delete the installed font files and run `registry/Plangothic-Uninstall.reg` to remove the fallback registry entries.

> For advanced fallback setups, see the [experimental fallback guide](./registry/Experimental/README.md).

#### macOS / Linux / Mobile Devices

- Install **both separate TTF (or OTF) files (P1 and P2)** directly so applications can render glyphs from the full extension range reliably.

## FAQ & Troubleshooting

### 1. Why are there two font files (P1 and P2)?
A single font file can hold at most 65,535 glyphs, while the total number of CJK Unified Ideographs far exceeds that limit.

### 2. Why do some rare characters still show as blank boxes (□) after installing the TTC file?
- **Cause**: The TTC works on Windows, but mobile devices and certain desktop apps only load the first font inside a TTC collection (usually P1), leaving P2 glyphs unavailable.
- **Fix**: Install the two separate TTF files (P1 and P2) instead, or configure your app to fall back across both P1 and P2.

### 3. Why does this project include a few characters from the basic block and Extension A?
Plangothic is meant to supplement Source Han Sans—use Source Han Sans directly for the basic block and Extension A. The few characters included from those blocks either had glyph changes in Unicode or differ from the project's glyph standard (checked against major fonts and Unicode code charts).

### 4. Are other weights, regional glyph forms, CTL, or IVS planned?
No. Plangothic is a utility display font similar to [Unifont](https://unifoundry.com/unifont). Complex text layout (CTL) and ideographic variation sequences (IVS) are out of scope, and adding other weights or regional forms is not planned due to project scale. You are welcome to create a derivative font under the open-source license.

## Notices & Disclaimer

- **Glyph polish & standard differences**: Project contributors are not professional type designers, so some added glyphs may appear slightly uneven or differ in style from Source Han Sans. Additionally, some Chinese national-standard glyphs do not strictly match the [official Unicode code charts](https://www.unicode.org/charts/); please avoid using this font if exact chart parity is required.
- **No warranties or liability**: The authors make no express or implied warranties regarding glyph data accuracy or rendering on your device, and assume no liability for any system damage, claims, or legal disputes arising from use of the font.
- **Non-political statement**: All content in this repository carries no political intent, metaphor, or purpose, and is unrelated to any political activity.

## License

- **Font files ([SIL Open Font License 1.1](LICENSE-OFL.txt))**: Free for personal and commercial use without fee, notice, or attribution; free to redistribute or embed in software/hardware. Modified versions **must be released under SIL OFL 1.1 and must not use the reserved names “Plangothic” or “遍黑”** (format-only conversions may keep the names). **Selling the font files on their own is prohibited** (bundling with paid software or hardware is permitted). An unofficial Simplified Chinese translation is available at [Maoken](https://www.maoken.com/ofl).
- **Build & development code ([MIT License](LICENSE-MIT.txt))**: Source code, scripts, and config files in this repository may be freely used, modified, and distributed, including commercially.

> Using any content in this repository indicates agreement to these licenses. Any failure or delay by the authors to enforce license rights does not constitute a waiver of those rights.

## Contributing & Contact

Questions, bug reports, and glyph suggestions are welcome via [GitHub Issues](https://github.com/Fitzgerald-Porthmouth-Koenigsegg/Plangothic_Project/issues) (off-topic submissions are prohibited) or through the channels below:

- **GitHub**: https://github.com/Fitzgerald-Porthmouth-Koenigsegg
- **Twitter (X)**: https://twitter.com/Fitzgerald_P_K_/
- **Email**: 374601620@qq.com (backup: fitzgeraldkoenigsegg@gmail.com)

> Contributors with basic knowledge of regional glyph forms, glyph design, or Unicode are welcome to join and help improve the project.

## Contributors & Acknowledgments

- **Main contributors**: [Usagixineist](https://github.com/Usagixineist), [WAAO-SCREAMER](https://github.com/WAAO-SCREAMER), Nachicraft, Magnetshroom
- **Technical assistance**: [0xAA55](https://github.com/0xAA55), [Baysoftware](https://github.com/yi-bai), Boris Ivanovich, [Henry Chan](https://github.com/hfhchan), [Hulenkius](https://github.com/Hulenkius), [Losketch](https://github.com/Losketch)
- **Referenced fonts & tools**:
    - [Source Han Sans](https://github.com/adobe-fonts/source-han-sans)
    - Other Noto fonts
    - [Sukima Gothic (すきまゴシック)](https://oppekebekkanko.booth.pm/items/2117070) by [oppekebekkanko](https://oppekebekkanko.booth.pm/)
    - [Chiron Hei HK](https://github.com/chiron-fonts/chiron-hei-hk), [Zhudou-Sans](https://github.com/Buernia/Zhudou-Sans) by [Buernia](https://github.com/Buernia)
    - [Zi.tools](https://zi.tools) by [Yi Bai](https://github.com/yi-bai)
    - [Gothic Nguyen](https://github.com/TKYKmori/Gothic-Nguyen)
    - [Official Unicode code charts](https://www.unicode.org/charts/)
    - [Unihan database](https://www.unicode.org/Public/18.0.0/ucd/Unihan.zip)
    - [Shokaki Hentaigana Gothic](https://shokaki.booth.pm/items/5633978) by [ぼんのう堂](https://shokaki.booth.pm)
    - [Unicodia](https://github.com/Mercury13/unicodia/)
    - [Shanggu Sans](https://github.com/GuiWonder/Shanggu)
    - [Chill Duan Sans](https://github.com/Warren2060/ChillDuanSans)
    - [GenZui Sans](https://github.com/mkpoli/GenZui)

Thanks to everyone else who has supported or contributed to the project.

## About "The Planiverse"

Founded by Fitzgerald in December 2023, the Planiverse font family includes the following subprojects:

| Subproject | Base / Reference | Status |
| :--- | :--- | :--- |
| **Plangothic** | Source Han Sans (Mainland China standard) | Actively following latest Unicode |
| **Planwritzen** | Fitzgerald's handwriting (Plangothic glyph forms) | Project created; no homepage yet |
| **Planschrift** | Huiwen Mincho (targeting Plangothic coverage) | Created with [homepage](https://github.com/Fitzgerald-Porthmouth-Koenigsegg/Planschrift_Project); in progress |
| ***Planseal*** | *Shuowen Jiezi* small seal script | Merged into Plangothic, Planwritzen, and Planschrift (Unicode 18.0 Seal block) |
| ***Plangul*** | Source Han Sans (ideograph-style Hangul) | Merged into Plangothic |
| **Planicon** | Ideograph icons from [Zi.tools](https://zi.tools/) (mainly Basic & Ext A) | Project created; tentative name, no homepage |
| **Plantsing** | Wuying Hall *Kangxi Dictionary* | Not yet created; tentative name |
| **Planfixibit** | [Fixedsys Excelsior](https://github.com/kika/fixedsys) | Not yet created; tentative name |
| **Plantone** | *Kaicheng Stone Classics* | Not yet created; tentative name |

> [!NOTE]
>
> Strictly speaking, Planicon, Planfixibit, and Plangul fall outside the family's formal criteria and are listed here for convenience; Planicon may carry copyright risks.

## Star History

[![Star History Chart](https://api.star-history.com/chart?repos=fitzgerald-porthmouth-koenigsegg/plangothic_project&type=date&legend=top-left)](https://www.star-history.com/?repos=fitzgerald-porthmouth-koenigsegg%2Fplangothic_project&type=timeline&legend=top-left)
