# カルガミ（ブラウザ版）

PDFを軽くする道具です。ブラウザ（Edge・Chrome）で開くだけで使えます。

**使う：https://kiokulabo.github.io/karugami/**

1. 上のページを開く
2. PDFを点線の中へドラッグする
3. 「ダウンロード」フォルダーにできた「S〜.pdf」を使う

- PDFは、お使いのパソコンの中だけで処理します。外へは送りません。
- 元のPDFはそのまま残ります。
- 軽くしたPDFは、文字の選択と検索ができなくなります。
- パスワード付きのPDFは扱えません。

## 使っている部品
[PDF.js](https://mozilla.github.io/pdf.js/) 5.3.34（Mozilla Foundation、Apache License 2.0）と、その付属の部品。ライセンスは `部品` フォルダーにあります。

`src.html` を直して `python3 build.py` を実行すると、1つのHTML（カルガミ.html）にまとまります。それを index.html として公開しています。

Kioku Labo
