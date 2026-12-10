# sidescroller

横スクロールのアクションゲーム（全10面）。HTML 1枚で、外部のライブラリを使わない。

- 遊ぶ: https://rh-rep.github.io/sidescroller/
- 最新は `index.html`。古い版と試作は `versions/` にそのまま置いてある（例: https://rh-rep.github.io/sidescroller/versions/game_v3.html ）。
- 仕様・コードの作り・分かっている問題・テストの走らせ方は [docs/HANDOFF.md](docs/HANDOFF.md)。
- 面ごとのギミックの単位（ユニット）とデザインの意図は [stages/](stages/) の CSV（`stage01.csv`〜`stage10.csv`）。
- ボスを倒すと宝（鍵のかけら・剣・王冠）が出て、取るとクリア。設計の資料は [docs/design/](docs/design/)。
- 見た目は「切り絵と和紙」：染め紙を切って重ねた絵。候補と比べたページは [docs/design/art/](docs/design/art/)。

## 操作

- 移動 ←→ / A D、ジャンプ Space / Z / W / ↑（長押しで高く）、剣 X / J / K（ステージ5から）
- ポーズ P / Esc、または画面右上の ⏸
- EASY モード（HP 10倍）：ステージ選択の右上のボタン（キーボードは E）
- スマホ: 横向きの全画面で遊ぶ。移動は左下の輪（スティック）：画面の左側を押した所が輪の中心より右なら右、左なら左、ジャンプ・剣は右のボタン

## 手元で使う

- スマホで全画面にするには、ホーム画面に追加してアイコンから開く。手順は、スマホのブラウザで開くとタイトル画面に出る「📲 全画面で遊ぶ方法」から見られる。
- `start.command`: `index.html` をブラウザで開く。
- `update.command`: このフォルダ（clone）に最新を取り込む（`git pull --ff-only`）。
- データ: クリアした面と中間セーブ（1つ）はブラウザの localStorage（`sidescroll10_progress`）に残る。中間セーブは、その面をクリアするか「やり直し」で消える。ファイルには何も書かない。記録（`log/`）も作らない。

## Windows で使う

- 要るもの: Chrome か Edge だけ。テストを回すときは Node と Python 3。
- 起動: `start.bat` をダブルクリック（`index.html` を既定のブラウザで開く）。同じフォルダに `update.bat` があれば、開く前に取り込む。
- データ: Mac と同じでブラウザの localStorage。Mac とは共有されない。
- テスト: `sh extract.sh` の代わりに `cd tests` してから `py -3 extract.py`。あとは `node ui.js` などそのまま。
- Windows で使えない機能: なし。

## テスト

Node で、描画を空にしてゲームを動かす（ブラウザ不要）。

```sh
cd tests
sh extract.sh            # index.html から g.js を取り出す
node ui.js               # デバッグモードの角のタップと、ステージ選択
node k.js                # ボス部屋での気合いと、やられたあとのHP
node save.js             # 中間セーブが再読み込みのあとも残るか
node route.js            # 全10面をボス部屋まで通れるか（道筋の自動プレイ）
node units.js            # CSV とコードのユニットの並びが一致するか
node back.js             # 落ちると戻される道：ダメージなしで上り直せるか
node reward.js           # ボスを倒したあと宝を取ってクリアできるか
node robo.js             # ロボアーム戦の避けやすさと届きやすさ
node gh.js info          # 全10面の地形の概要
```

ほかのテストは [docs/HANDOFF.md](docs/HANDOFF.md) の6章。

## 公開

GitHub Pages で、main ブランチの直下をそのまま公開している（`.nojekyll`）。main に push すると、1〜2分で上の URL に出る。

## 改善のコメント（右上の !）

公開向けのゲームなので、画面に「!」は付けない（開発側の共通の決まりの例外）。改善の要望は GitHub の Issue に直接書く。Issue #1 はシステム用。
