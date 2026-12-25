# Font source files

The directory contains several kinds of font source material:

- `Plangothic-Regular.7z` contains the FontCreator-exported P1 and P2 TTF files
  used by the current automated build.
- `PlangothicP1-Regular.ufoz` and `PlangothicP2-Regular.ufoz` are retained as
  version-controlled design and research materials.

The UFOZ files can also be used for an experimental FontForge build. This path
is independent of the regular GitHub Actions build and is not recommended for
producing release fonts. The current release workflow uses the TTF files in
`Plangothic-Regular.7z`.

## Experimental UFO build

Install [FontForge](https://fontforge.org/), then run the following command
from this directory:

```bash
fontforge -script build.py
```

The script extracts each `.ufoz` file to a temporary directory, opens the
resulting UFO with FontForge, and writes the generated TTF files to the
repository's `build/` directory. Temporary extraction files are removed after
processing.

You can specify alternate input and output directories and limit the number of worker processes. Use `--jobs 1` to build sequentially:

```bash
fontforge -script build.py --source-dir . --output-dir ../build --jobs 1
```

This experimental path is provided for testing and research. Fonts generated
directly from UFO may differ from the FontCreator-exported source fonts and
should not be treated as release artifacts without independent validation.

---

# 字体源文件

本目录包含几类字体源资料：

- `Plangothic-Regular.7z` 包含由 FontCreator 导出的 P1、P2 TTF 文件，
  是当前自动化构建实际使用的输入。
- `PlangothicP1-Regular.ufoz` 和 `PlangothicP2-Regular.ufoz` 作为设计源资料、
  版本管理及研究资料保留。

UFOZ 文件仍然可以用于 FontForge 实验性构建。该流程独立于常规的
GitHub Actions 构建，不建议用于生成正式发行字体。当前发行流程使用的是
`Plangothic-Regular.7z` 中的 TTF 文件。

## 实验性 UFO 构建

安装 [FontForge](https://fontforge.org/) 后，在本目录运行：

```bash
fontforge -script build.py
```

脚本会将每个 `.ufoz` 文件解压到临时目录，使用 FontForge 打开解压后的 UFO，
并将生成的 TTF 文件写入仓库根目录下的 `build/`。处理完成后，临时解压文件
会自动清理。

也可以指定其他输入、输出目录，并限制并行进程数。使用 `--jobs 1` 可以顺序构建：

```bash
fontforge -script build.py --source-dir . --output-dir ../build --jobs 1
```

该实验性流程用于测试和研究。直接从 UFO 生成的字体可能与 FontCreator
导出的源字体存在差异，未经独立验证不应作为正式发行产物。
