# Pokémon Heart & Soul 日本語攻略ノート

非公式のスマホ向け攻略データベース。対象資料: v2.0.6。

- 開発元の公開資料から、ゲーム由来の数値・名称・出現場所・習得技などの事実データを抽出。
- PokeAPIの名称データと独自の用語辞書で日本語表示。日本語・英語の検索に対応。
- 原典の画像、文章、HTML/CSS/JSは転載しません。未確認の用語は原文を残します。
- 原典の攻略チャートは旧版用。長文攻略・FAQ・育成等は全文翻訳ではなく、独自概要と出典リンクを掲載。
- 毎週月曜 UTC 18:20 に再生成。変更による抽出エラーはCIの検証で検知します。

## 公開
Settings → Pages → Build and deployment → Source: GitHub Actions を選択。
Actions → Build Japanese guide → Run workflow から初回ビルド。

## ローカル
```sh
pip install lxml
python scripts/build.py
python scripts/check.py
python -m http.server 8000 --directory site
```

## 出典
- [Heart & Soul 開発チームの資料](https://pokemonhns-development.github.io/pokehns-expansion-documentation/)
- [PokeAPI 名称データ](https://github.com/PokeAPI/pokeapi)

本ページは株式会社ポケモン・任天堂・ゲームフリークおよびHeart & Soul開発チームの公式サイトではありません。ROM・ゲーム画像の配布は行いません。

## 実プレイ攻略チャート（日本語パッチ v1.8.19）
提供されたROMの起動から29ばんどうろでの野生戦まで実プレイで確認し、撮影したゲーム画面28枚を掲載。後半は開発元の旧版攻略資料を参考にした独自の暫定ルートで、実機未確認の章は明記しています。ゲーム本体やセーブステートは公開しません。図鑑等の自動生成データは引き続き v2.0.6 の開発元資料に基づきます。
