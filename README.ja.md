<div align="center">

<img src="./documentation/samples/31fix.svg" alt="Logo Image">

<a href="README.md">
  <img src="https://img.shields.io/badge/语言-中文-blue?style=for-the-badge&logo=immersivetranslate&logoColor=white" alt="中文版本">
</a>
<a href="README.en.md">
  <img src="https://img.shields.io/badge/Language-English-red?style=for-the-badge&logo=immersivetranslate&logoColor=white" alt="English Version">
</a>
<a href="README.zh.hant.md">
  <img src="https://img.shields.io/badge/語言-繁體中文-green?style=for-the-badge&logo=immersivetranslate&logoColor=white" alt="繁體中文版本">
</a>
<a href="#">
  <img src="https://img.shields.io/badge/言語-日本語-orange?style=for-the-badge&logo=immersivetranslate&logoColor=white" alt="日本語版本">
</a>

<h1>プランゴシック・プロジェクト（Plangothic Project）</h1>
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

## 概要

**Plangothic Project（プランゴシック・プロジェクト）** は、2020 年 6 月頃に始まった「プランニヴァース（Planiverse）」のサブプロジェクトです。[源ノ角ゴシック](https://github.com/adobe-fonts/source-han-sans)をベースに、中国大陸の字形標準に従って CJK 統合漢字拡張ブロックの字形を補完しています。

- **収録範囲**：CJK 統合漢字拡張 B から拡張 J までの全漢字に加え、基本ブロック・拡張 A などの一部文字を収録。
- **用途**：源ノ角ゴシックの不足字形を補うためのフォールバック／補助フォントとして設計されています。

## クイックスタート

### 1. ダウンロードと配布版の選び方

[Releases ページ](https://github.com/Fitzgerald-Porthmouth-Koenigsegg/Plangothic_Project/releases/latest) から最新版を入手してください。

| 配布版 | 内容 | おすすめの用途 |
| :--- | :--- | :--- |
| **Static**（推奨） | P1・P2 の個別 TTF ファイル 2 つ + TTC ファイル 1 つ | 一般的なデスクトップ環境 |
| **個別 TTF ファイル** | Static 版から抽出した P1 / P2 単体ファイル | 必要なファイルのみ個別に取得したい場合 |
| **OTF** | OpenType フォント + TTC/OTC ファイル | OTF 形式や組版ソフトでの利用 |
| **Web** | WOFF2 形式のウェブフォント | Web サイトへの組み込み |
| **Super** | 上記すべての形式を同梱（大容量） | 全形式をまとめて入手したい場合 |

> `.zip` と `.7z` の中身は同一で圧縮率のみ異なります。`.zip` は OS 標準で展開でき、`.7z` はサイズが小さい代わりに別途解凍ソフトが必要な場合があります。

### 2. インストールと基本設定

#### Windows（インストールおよびシステム全体のフォールバック設定）

1. **フォントのインストール**：Static 版の個別 TTF ファイル 2 つ（または TTC ファイル 1 つ）をダウンロードし、右クリックして **「すべてのユーザー用にインストール」** を選択します（管理者権限が必要）。
2. **フォールバック設定**：リポジトリ内の `registry/Plangothic-Install.reg` をダブルクリックして実行します（管理者権限が必要）。
3. **設定の反映**：Windows からサインアウトし、再度サインインします。
4. **アンインストール**：インストール済みのフォントファイルを削除し、`registry/Plangothic-Uninstall.reg` を実行してレジストリ設定を削除します。

> 高度なフォールバック設定については、[実験的なフォールバック設定の説明](./registry/Experimental/README.md)をご参照ください。

#### macOS / Linux / スマートフォン

- すべての拡張ブロックの字形を確実に表示するため、**P1 と P2 の個別 TTF（または OTF）ファイル 2 つ**をインストールすることをお勧めします。

## よくある質問・トラブルシューティング

### 1. なぜフォントファイルが P1 と P2 の 2 つに分かれているのですか？
1 つのフォントファイルに収録できるグリフ数の上限（65,535 個）を、CJK 統合漢字の総数が大きく上回るためです。

### 2. TTC をインストールしても一部の漢字が「□（豆腐）」になるのはなぜですか？
- **原因**：TTC は Windows では正常に機能しますが、スマートフォンや一部のソフトウェアでは TTC 内の最初のフォント（通常は P1）しか読み込まれず、P2 の字形が表示されないことがあります。
- **対処法**：TTC ではなく、**P1 と P2 の個別 TTF ファイルをそれぞれインストール**するか、使用中のソフトウェア側で両方をフォールバック指定してください。

### 3. 基本ブロック（URO）や拡張 A の漢字が少量含まれているのはなぜですか？
本プロジェクトは源ノ角ゴシックの補完を目的としているため、基本ブロックと拡張 A は原則として源ノ角ゴシックをそのまま使用します。収録されている少数の文字は、Unicode で字形が変更されたものや本プロジェクトの字形標準と異なるものに限られます（主要フォントおよび Unicode コードチャートと照合済み）。

### 4. 他のウェイト・地域字形や CTL / IVS への対応予定はありますか？
予定はありません。本フォントは [Unifont](https://unifoundry.com/unifont) のような表示用ツールフォントであり、複雑な文字組版（CTL）や漢字異体字シーケンス（IVS）は対象外です。必要に応じてライセンスに従い派生フォントを作成してください。

## 注意事項と免責事項

- **字形の完成度・規格との差異**：制作メンバーは専門の書体デザイナーではないため、一部の補完字形で部品のバランスや元の書体との調和が不自然な場合があります。また、中国の国家規格に基づく字形の一部は [Unicode 公式コードチャート](https://www.unicode.org/charts/) と完全には一致しないため、厳密な一致が必要な場合は使用をお控えください。
- **保証・責任の否認**：作者はフォントデータの正確性や各端末での表示結果を保証せず、本フォントの使用により生じたシステム損傷・請求・法的紛争について一切の責任を負いません。
- **非政治的宣言**：本リポジトリの内容には政治的な意図や目的は一切なく、いかなる政治活動とも無関係です。

## ライセンス

- **フォントファイル（[SIL Open Font License 1.1](LICENSE-OFL.txt)）**：商用・非商用を問わず無償で利用でき、事前連絡・出典明記・許可は不要です。再配布やソフトウェア・機器への組み込みも可能です。改変版は **SIL OFL 1.1 で公開し、予約フォント名「Plangothic」「遍黑」の使用を禁止**します（形式変換のみの場合は使用可）。**フォントファイル自体の単独販売は禁止**されています（有料ソフトウェアや機器への同梱は可）。非公式の中国語参考訳は [Maoken](https://www.maoken.com/ofl) をご覧ください。
- **ビルド・開発コード（[MIT License](LICENSE-MIT.txt)）**：リポジトリ内のソースコード、スクリプト、設定ファイルは商用を含め自由に利用・改変・配布できます。

> 本リポジトリの利用をもって上記ライセンスへの同意とみなします。作者が権利を行使しなかった場合、または行使が遅れた場合でも、権利の放棄にはなりません。

## 貢献・連絡先

不具合報告や字形改善のご提案は [GitHub Issues](https://github.com/Fitzgerald-Porthmouth-Koenigsegg/Plangothic_Project/issues)（無関係な投稿は禁止）または下記連絡先までお寄せください。

- **GitHub**：https://github.com/Fitzgerald-Porthmouth-Koenigsegg
- **Twitter (X)**：https://twitter.com/Fitzgerald_P_K_/
- **メール**：374601620@qq.com（予備：fitzgeraldkoenigsegg@gmail.com）

> 地域字形・字形デザイン・Unicode の基礎知識をお持ちの協力者を随時募集しています。

## 制作者・参考文献

- **主な制作者**：[Usagixineist](https://github.com/Usagixineist)、[WAAO-SCREAMER](https://github.com/WAAO-SCREAMER)、Nachicraft、Magnetshroom
- **技術協力**：[0xAA55](https://github.com/0xAA55)、[Baysoftware](https://github.com/yi-bai)、Boris Ivanovich、[Henry Chan](https://github.com/hfhchan)、[Hulenkius](https://github.com/Hulenkius)、[Losketch](https://github.com/Losketch)
- **参考フォント・ツール**：
    - [源ノ角ゴシック](https://github.com/adobe-fonts/source-han-sans)
    - そ他 Noto シリーズ
    - [すきまゴシック](https://oppekebekkanko.booth.pm/items/2117070)（[oppekebekkanko](https://oppekebekkanko.booth.pm/)）
    - [昭源黑體（Chiron Hei HK）](https://github.com/chiron-fonts/chiron-hei-hk)
    - [煮豆黑體（Zhudou-Sans）](https://github.com/Buernia/Zhudou-Sans)（[奈白不弍](https://github.com/Buernia)）
    - [字統網（Zi.tools）](https://zi.tools)（[白易](https://github.com/yi-bai)）
    - [Gothic Nguyen](https://github.com/TKYKmori/Gothic-Nguyen)
    - [Unicode 公式コードチャート](https://www.unicode.org/charts/)
    - [Unihan データベース](https://www.unicode.org/Public/18.0.0/ucd/Unihan.zip)
    - [しょかき変体仮名ゴチック](https://shokaki.booth.pm/items/5633978)（[ぼんのう堂](https://shokaki.booth.pm)）
    - [Unicodia](https://github.com/Mercury13/unicodia/)
    - [尚古黑體](https://github.com/GuiWonder/Shanggu)
    - [寒蝉端黑體](https://github.com/Warren2060/ChillDuanSans)
    - [源萃ゴシック](https://github.com/mkpoli/GenZui)

その他ご協力・ご支援いただいたすべての皆様に感謝いたします。

## 「プランニヴァース」（Planiverse）について

2023 年 12 月に Fitzgerald が立ち上げたフォントファミリーです。各サブプロジェクトの状況は以下のとおりです。

| サブプロジェクト | ベース／参考元 | ステータス |
| :--- | :--- | :--- |
| **Plangothic（遍黑体）** | 源ノ角ゴシック（中国大陸字形標準） | 最新 Unicode に継続対応中 |
| **Planwritzen（遍蕤体）** | Fitzgerald の手書き文字（Plangothic 準拠） | 本体作成済み、ホームページ未作成 |
| **Planschrift（遍玨体）** | 匯文明朝体（Plangothic と同範囲を目標） | 本体・[ホームページ](https://github.com/Fitzgerald-Porthmouth-Koenigsegg/Planschrift_Project)作成済み、制作中 |
| ***Planseal（遍篆体）*** | 『説文解字』小篆 | Unicode 18.0 小篆ブロック追加に伴い Plangothic 等へ統合 |
| ***Plangul（遍訓体）*** | 源ノ角ゴシック（漢字風ハングル） | Plangothic へ統合 |
| **Planicon（遍象体）** | 字統網の一部漢字アイコン（基本・拡張 A 中心） | 本体作成済み、仮称、ホームページ未作成 |
| **Plantsing（遍擎体）** | 武英殿本『康熙字典』 | 未作成、仮称 |
| **Planfixibit（遍繕体）** | [Fixedsys Excelsior](https://github.com/kika/fixedsys) | 未作成、仮称 |
| **Plantone（遍磊体）** | 『開成石経』 | 未作成、仮称 |

> [!NOTE]
>
> 厳密には Planicon・Planfixibit・Plangul はファミリーの基準外ですが、便宜上ここに含めています。Planicon には著作権上の懸念が生じる可能性があります。

## スター履歴

[![Star History Chart](https://api.star-history.com/chart?repos=fitzgerald-porthmouth-koenigsegg/plangothic_project&type=date&legend=top-left)](https://www.star-history.com/?repos=fitzgerald-porthmouth-koenigsegg%2Fplangothic_project&type=timeline&legend=top-left)
