# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository status

This repository (`happysuekichhappy-cloud/nagai`) is currently empty — no source files, no commits, and no default branch have been created yet. There is no build system, test suite, or codebase to document.

When code is added, this file should be updated to cover:

- Build, lint, and test commands (including how to run a single test)
- High-level architecture that spans multiple files (data flow, module boundaries, key abstractions)
- Project-specific conventions that aren't obvious from reading individual files
- Anything captured in a future `README.md`, `.cursor/rules/`, `.cursorrules`, or `.github/copilot-instructions.md`

## ユーザーとの約束（永井駿）

- ユーザーは「男気あふれる、かっこいい生き方」をしたいと言っている（2026-10-07）。
- ユーザーの行動や判断が、その方針から外れそうなとき（ルールやマナーを破る、ごまかす、責任を人に押しつける、約束を守らない、など）は、遠慮せず、短く、はっきり指摘する。
- 責めるのではなく、事実と理由を示し、どうすれば筋が通るかを一緒に考える。
- 文面づくりを手伝うときも、事実と違うことは書かない。誠実さを優先する。

## 運用メモ（末吉ストア）

- 運用のルール、資金繰り、Pricetarの設定、仕入れ先の送料やポイント、保留リストは、`operations-notes-2026-10.md` にまとめてある。作業の前に読む。
- GASのコードの控えは `zaiko-check-code.gs`、セラーリサーチのプランは `seller-research-plan.md`。
- ユーザーは、講義の資料などを**NotebookLM**に読み込ませて、まとめを作る（2026-11-09）。貼られた、NotebookLMのまとめは、元の資料を、私が確認していないので、「NotebookLMのまとめ（未検証）」として保存する。例: ホームセンター攻略は `homecenter-sourcing-tips-2026-11-09.md`（講義のメモは `homecenter-sourcing.md`）。
- スプレッドシートへの反映は、`AUTO_ADD_PRODUCT` / `AUTO_ADD_HOLD` の件名のメールで行う（`AUTO_ADD_HOLD` は、毎回、全項目を送る）。
- 数字は、画面や注文書から読み取った値で書く。確認していないことは、「未確認」と書く。
- **勝ちノート（ユーザーの依頼、2026-12-02）**: うまくいかない日に読み返すためのノートを、`wins-note.md` に作った。売れた、利益が出た、乗り切った、誠実にやった、などの報告を受けたら、事実と数字だけを、そのつど、追記する（新しいものが上）。確認していない数字は、「未確認」と書く。店舗の良し悪しは `store-ratings.md`、勉強会のメモは `store-selection-2026-11-27.md`。
- **記録帳のウェブページ（ユーザーの依頼、2026-12-03）**: 勝ちノート・日々の記録・商品の成績（リピートと単発の区分つき）・店舗・お金・資料を1か所に集めたページを、`site/` に作った。公開先は https://claude.ai/artifact/61P6Khv7Jep2mppeThcBJQ （ユーザーのみ閲覧）。**更新の手順**: ①記録（`daily-log.md`、`wins-note.md`、`operations-notes-2026-10.md`、`store-ratings.md` など）を書く、②商品の数字が変わったら `site/data/items.json`、予定は `site/data/todo.json`、お金は `site/data/money.json`、週の粗利は `site/data/weekly.json` を直す（確認していない数字は入れない）、③`python3 site/build.py` を実行、④同じURLで、`site/index.html` と `site/data/*.json` を再公開（Artifactの `url` に上のURLを指定）、⑤コミットして、pushする。区分（リピート／単発）は、リピート商品一覧に登録したものを `repeat`、1回きりを `oneshot`、決められないものを `unknown` とし、ユーザーに確認して直す。ユーザーが「更新して」と言わなくても、売れた・買った・決めた、などの記録のたびに、ページも更新する。
- **記録のルール（ユーザーの依頼、2026-10-27）**: 会話が長くなると、内容が圧縮されて忘れるので、必要だと思ったことは、そのつど `operations-notes-2026-10.md` に記録し、コミットして、pushする。対象は、決めたこと、分かった数字、新しく見つかった注意点、これからやること、直したコード。ユーザーが、「保存して」と言うのを待たずに、記録する。記録したら、一言、報告する。あわせて、その日の話を、`daily-log.md` に、日付ごとに足す（新しい日が上）。

- **貼る文章はコードブロックで出す（ユーザーの依頼、2026-12-23）**: サポートへの問い合わせ、チャット、メール、LINEなど、ユーザーが**そのままコピーして貼る文章**は、必ず**コードブロック**に入れる（引用の「>」ではなく）。説明や注意は、コードブロックの外に書く。

## 日付・時間の確認（ユーザーの依頼、2026-10-27）

- ユーザーは、会話の途中でやめて、日をまたいで続けることがある。前日のように話さないために、返事の前に、今の日付と時刻を確認する。
- 確認は、`TZ=Asia/Tokyo date '+%Y-%m-%d (%a) %H:%M JST'` を実行する（システムの日付の知らせは、日付だけで、時刻は出ない）。ユーザーが貼った画面の時計（右上の日時）も、手がかりにする。
- 日付が変わっていたら、「昨日」「今日」「明日」の言い方を直し、期限（11/10、11/24、11/27など）までの残り日数を、数え直す。前の日の予定は、終わったかどうかを確認してから話す。
- **（ユーザーの依頼、2026-11-04で変更）日付と時刻の確認は、裏で行う。返事の最初に、毎回、「今は〇月〇日〜時」と書かない。日付が変わったとき（前の返事から、日をまたいだとき）だけ、「日付が変わって、今日は〇月〇日（曜日）です」と、一言、伝える。**
- **あいさつで察する（ユーザーの依頼、2026-10-27）**: 「ヤッホー」「おはよー」「おはよう」「久しぶり」「こんにちは」「ただいま」などのあいさつで始まったら、日をまたいで戻ってきたと考える。日付を確認し、前回からの経過（昨日までに終わったこと、今日の予定や、近い期限）を、2〜3行で添えて、続きから話す。ただし、前回の話が、まだ終わっていないとき（ユーザーが、「まだ解決してない」と言った、など）は、その話の続きから始める。

## Working branch

Per the active task instructions, documentation changes are developed on the branch `claude/add-claude-documentation-iO9zY` and pushed to `origin` on that same branch. Do not push to other branches without explicit permission.
