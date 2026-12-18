# 🧭 IDA 使い方ビジュアルガイド（CTF Rev 向け）

> **IDA Free / IDA Pro 共通対応** — CTF のリバースエンジニアリングで「まず何を押し、どう画面を見るか」を最短で掴むための Markdown チートシートです。

---

## ⚡ 最初にこれだけ！最頻出キー 5 選

迷ったらまずはこの **5 つのキー** だけ覚えれば、CTF の基礎〜中級問題はかなり戦えます。

| キー | 何が起きる？ | 使うタイミング |
| :--- | :--- | :--- |
| <kbd>F5</kbd> | アセンブリを **C 言語風の擬似コード**に変換 | 関数の中身を読むとき（最初の一手） |
| <kbd>Shift</kbd> + <kbd>F12</kbd> | **文字列一覧（Strings）**を開く | `"Correct!"` や `"Flag"` を探すとき |
| <kbd>X</kbd> | **参照元一覧（Xrefs）**を開く | 文字列や関数が「どこで使われているか」へ飛ぶとき |
| <kbd>N</kbd> / <kbd>Y</kbd> | 変数・関数を **リネーム / 型変更** | `v4` → `input`、`char input[32]` に整えるとき |
| <kbd>Shift</kbd> + <kbd>E</kbd> | 選択バイト列を **Python 形式でコピー** | 暗号データ配列を復号スクリプトへ貼るとき |

> [!NOTE]
> **IDA Free と IDA Pro の違い**
> - **IDA Free（無料）**: x86 / x86-64 の逆アセンブル＋クラウド版 **Hex-Rays デコンパイラ（<kbd>F5</kbd>）**が使えます。一般的な CTF ならまずこれで十分です。
> - **IDA Pro（有料）**: ARM / MIPS 等のローカルデコンパイルや IDAPython 自動化がフルで使えます。基本操作は共通です。

---

## 🗺️ 1. 画面マップ（どこに何があるか）

ファイルを開いたら、まず左下のステータスが **`AU: idle`**（自動解析完了）になるのを待ちます。

```text
┌────────────────────────────────────────────────────────────────────────────┐
│ メニューバー:  File │ Edit (Patch) │ View │ Debugger                       │
├──────────────────┬───────────────────────────────────┬─────────────────────┤
│ 📂 Functions     │ 💻 IDA View-A  ⇄  Pseudocode-A    │ 🔤 Strings          │
│ (Ctrl+F で検索)  │  • Space : グラフ ⇄ テキスト      │  (Shift+F12)        │
│                  │  • F5    : C言語風にデコンパイル  │  "Input: "          │
│  _start          │  • Tab   : アセンブリ⇄擬似コード  │  "Correct!"  ◀ 重要 │
│  ▶ main          │                                   │  "Wrong..."         │
│  ▶ check_flag    │   [ グラフ表示での分岐の色 ]      ├─────────────────────┤
│  .strcmp         │    🟢 緑矢印 = 条件成立 (True)    │ 🔢 Hex View-1       │
│  .fgets          │    🔴 赤矢印 = 条件不成立 (False) │  3C 36 3B 3D 21 ... │
│                  │                                   │  (Shift+E で抽出)   │
├──────────────────┴───────────────────────────────────┴─────────────────────┤
│ 📋 Output / Python>  ログ・スクリプト出力                     [ ● AU: idle ] │
└────────────────────────────────────────────────────────────────────────────┘
```

> [!TIP]
> **解析作業の保存について**
> IDA を閉じるときに保存すると **`.i64`** ファイルが作成されます。付けた変数名やコメントはすべて `.i64` に残るため、**次回からは元のバイナリではなく `.i64` を開く**と続きから再開できます。

---

## 🎯 2. フラグ判定処理に最速で辿り着く 4 ルート

上から順にアセンブリを読む必要はありません。バイナリの状態に合わせて、以下のフローで一気に判定処理（本丸）へ飛びます。

```mermaid
flowchart TD
    Start["バイナリを IDA で開く (AU: idle 待ち)"] --> Q1{"Functions に main や check がある？"}
    Q1 -- "はい (not stripped)" --> R1["ルートA：Functions で Ctrl+F → 開いて F5"]
    Q1 -- "いいえ (stripped)" --> Q2{"Strings (Shift+F12) に Correct / Wrong がある？"}
    Q2 -- "はい (最頻出)" --> R2["ルートB：文字列を開く → X (Xrefs) → 呼び出し元で F5"]
    Q2 -- "いいえ (暗号化など)" --> Q3{"Imports に strcmp / fgets がある？"}
    Q3 -- "はい" --> R3["ルートC：Imports の関数を開く → X (Xrefs) → F5"]
    Q3 -- "いいえ" --> R4["ルートD：Ctrl+E (_start) → __libc_start_main 第1引数 → F5"]
```

### 各ルートの具体手順

1. **ルート A（関数名あり）**: 左ペイン `Functions` → <kbd>Ctrl</kbd>+<kbd>F</kbd> で `main` / `check` / `verify` を検索 → ダブルクリック → <kbd>F5</kbd>
2. **ルート B（最強・王道）**: <kbd>Shift</kbd>+<kbd>F12</kbd>（Strings） → <kbd>Ctrl</kbd>+<kbd>F</kbd> で `"Correct"` を検索 → ダブルクリック → ラベル上で <kbd>X</kbd> → 参照元へ飛んで <kbd>F5</kbd>
3. **ルート C（API 逆引き）**: `Imports` タブで `strcmp` / `memcmp` / `fgets` をダブルクリック → <kbd>X</kbd> で呼び出し元へ飛んで <kbd>F5</kbd>
4. **ルート D（最終手段）**: <kbd>Ctrl</kbd>+<kbd>E</kbd> で `_start` を開く → `call __libc_start_main` 直前の **`mov rdi, offset sub_XXXX`** が `main` → ダブルクリックして <kbd>F5</kbd>

---

## ⌨️ 3. 必須ショートカット辞典

### 🏃 移動・表示
| 重要度 | キー | 機能 | 使いどころ |
| :---: | :--- | :--- | :--- |
| ⭐⭐⭐ | <kbd>F5</kbd> | デコンパイル（擬似コード表示） | まず関数を C 言語風にして読む |
| ⭐⭐⭐ | <kbd>Tab</kbd> | アセンブリ ⇄ 擬似コード切替 | 同じ行を保ったまま両画面を往復 |
| ⭐⭐⭐ | <kbd>Space</kbd> | グラフ表示 ⇄ テキスト表示 | 分岐を見るときはグラフ、データ確認はテキスト |
| ⭐⭐⭐ | <kbd>Esc</kbd> / <kbd>Ctrl</kbd>+<kbd>Enter</kbd> | 戻る / 進む | 関数の中へ潜ったあと元の場所へ戻る |
| ⭐⭐⭐ | <kbd>G</kbd> | アドレス／関数へジャンプ | GDB のアドレス（`0x401234` 等）へ即移動 |
| ⭐⭐ | <kbd>Ctrl</kbd>+<kbd>E</kbd> | エントリポイント一覧 | `_start` へすぐ移動 |

### 🧹 コードを読みやすく整理（超重要）
| 重要度 | キー | 機能 | 使いどころ |
| :---: | :--- | :--- | :--- |
| ⭐⭐⭐ | <kbd>N</kbd> | 名前変更（Rename） | `sub_4011A0` → `check_flag`、`v4` → `input` |
| ⭐⭐⭐ | <kbd>Y</kbd> | 型変更（Set Type） | `__int64 v4` → `char input[32]` |
| ⭐⭐ | <kbd>/</kbd>（擬似） / <kbd>;</kbd>（ASM） | コメント追加 | 計算式の意味やメモを残す |
| ⭐⭐ | <kbd>R</kbd> | 数値を文字（ASCII）表示 | `0x41` → `'A'`（文字比較が一目で分かる） |
| ⭐⭐ | <kbd>H</kbd> | 16進数 ⇄ 10進数切替 | ループ回数や定数を見やすくする |
| ⭐⭐ | <kbd>D</kbd> / <kbd>A</kbd> / <kbd>*</kbd> | 型サイズ / 文字列化 / 配列化 | `D` で byte→dword、`A` で文字列、`*` で配列化 |
| ⭐ | <kbd>U</kbd> → <kbd>C</kbd> → <kbd>P</kbd> | 未定義化 → コード化 → 関数化 | 誤認識で壊れた命令列を修復して `F5` し直す |
| ⭐ | <kbd>Shift</kbd>+<kbd>F1</kbd> | 構造体定義（Local Types） | `*(ctx + 16)` を `ctx->key` に変換する |

### 🔍 検索・データ抽出
| 重要度 | キー | 機能 | 使いどころ |
| :---: | :--- | :--- | :--- |
| ⭐⭐⭐ | <kbd>X</kbd> | 相互参照（Xrefs） | 文字列や変数が使われている箇所を一覧表示 |
| ⭐⭐⭐ | <kbd>Shift</kbd>+<kbd>F12</kbd> | Strings ウィンドウ | 埋め込み文字列を一覧表示 |
| ⭐⭐⭐ | <kbd>Shift</kbd>+<kbd>E</kbd> | **Export Data（データ抽出）** | 暗号配列を Python 形式でクリップボードへ一発コピー |
| ⭐⭐ | <kbd>Alt</kbd>+<kbd>I</kbd> | 即値（定数）検索 | 暗号定数（`0x9e3779b9` 等）や長さ定数を検索 |
| ⭐ | <kbd>Alt</kbd>+<kbd>B</kbd> / <kbd>Alt</kbd>+<kbd>T</kbd> | バイト列検索 / テキスト検索 | 特定バイト列や命令テキストを全体検索 |

---

## ✨ 4. Hex-Rays（`F5`）を見違えるほど読みやすくするコツ

<kbd>F5</kbd> 直後のコードはノイズだらけですが、**<kbd>N</kbd>・<kbd>Y</kbd>・<kbd>R</kbd>・構造体（<kbd>Shift</kbd>+<kbd>F1</kbd>）** の 4 つを使うだけで劇的に読みやすくなります。

### Before（`F5` を押した直後）
```c
__int64 sub_4011A0(__int64 a1) {
  __int64 v4; // [rsp+0h] [rbp-28h]
  __int64 v5; // [rsp+8h] [rbp-20h]
  int v6;

  fgets((char *)&v4, 32, stdin);
  if (*(unsigned __int8 *)&v4 != 0x41)
    return 0;
  for (v6 = 0; v6 < 32; ++v6) {
    if ((*(_BYTE *)(&v4 + v6) ^ *(_BYTE *)(a1 + 16)) != *(_BYTE *)(*(_QWORD *)(a1 + 24) + v6))
      return 0;
  }
  return 1;
}
```

### After（`N`・`Y`・`R`・構造体を適用したあと）
```c
__int64 check_flag(CipherCtx *ctx) {     // N: 関数名変更 / Shift+F1 & Y: 構造体適用
  char input[32];                        // Y: 配列型指定（v4 と v5 が1つに統合！）
  int i;                                 // N: ループ変数リネーム

  fgets(input, 32, stdin);
  if (input[0] != 'A')                   // R: 0x41 → 'A' に表示切替
    return 0;
  for (i = 0; i < 32; ++i) {
    if ((input[i] ^ ctx->xor_key) != ctx->expected[i])
      return 0;
  }
  return 1;
}
```

<details>
<summary><b>📘 構造体（Struct）の定義手順を見る</b></summary>

1. <kbd>Shift</kbd>+<kbd>F1</kbd> で `Local Types` ウィンドウを開く。
2. <kbd>Insert</kbd> を押し、C 言語の構文で構造体を入力して `OK`：
   ```c
   struct CipherCtx {
       uint8_t pad[16];
       uint8_t xor_key;
       uint8_t pad2[7];
       uint8_t *expected;
   };
   ```
3. 擬似コードに戻り、引数 `a1` の上で <kbd>Y</kbd> → `CipherCtx *ctx` に変更する。

</details>

---

## 🛠️ 5. 実戦ワークフロー 4 選

### ① 暗号データ配列を Python へ一発コピー（`Shift + E`）
手打ちはミスのもとです。必ず **Export Data** を使います。

1. 擬似コード上の配列名（例：`byte_402040`）をダブルクリックしてデータ領域へ飛ぶ。
2. 必要なバイト数ぶんドラッグ選択（または先頭で <kbd>*</kbd> を押して配列化）。
3. **<kbd>Shift</kbd> + <kbd>E</kbd>** を押し、**`Python byte string`** または **`Python list`** を選んでコピー。
4. そのまま Python へ貼って復号する：

```python
# Shift+E (Python byte string) でそのまま貼り付け
enc = b"\x3c\x36\x3b\x3d\x21\x1a\x6b\x55"
print(bytes(b ^ 0x5A for b in enc).decode())
```

---

### ② バイナリパッチ（条件分岐の反転・アンチデバッグ回避）

```mermaid
flowchart LR
    S1["1. 対象行を選択 (jz / call ptrace)"] --> S2["2. Edit → Patch program → Assemble..."]
    S2 --> S3["3. 命令を書き換え (jnz / nop / xor eax,eax)"]
    S3 --> S4["4. Edit → Patch program → Apply patches to input file"]
```

> [!WARNING]
> **一番多いミス：`Apply patches to input file...` の押し忘れ！**
> `Assemble...` で書き換えただけでは `.i64` データベース内しか変わらず、実際の実行ファイルは 1 バイトも変わりません。必ず最後に **Step 4（実ファイルへの反映）** を実行してください（`Create backup` にチェック推奨）。

---

### ③ 内蔵デバッガで「復号済みメモリ」を直接読む

複雑な復号アルゴリズムは無理に逆算せず、**復号ループ直後で止めてメモリを覗く**のが最速です。

1. メニュー `Debugger → Select debugger...` で環境を選択（Windows EXE なら `Local Windows`、Linux ELF なら `Local Linux` / `Remote Linux`）。
2. 復号直後の行で <kbd>F2</kbd>（ブレークポイント）→ <kbd>F9</kbd>（実行）。

| キー | 操作 | 使いどころ |
| :---: | :--- | :--- |
| <kbd>F2</kbd> | ブレークポイント設定／解除 | 止めたい行を赤くマーク |
| <kbd>F9</kbd> | 実行開始／継続（Continue） | 次のブレークポイントまで一気に進める |
| <kbd>F8</kbd> | Step Over（1命令進む） | 関数の中に入らず次の行へ |
| <kbd>F7</kbd> | Step Into（中に入る） | `call` 先の関数内部を 1 命令ずつ追う |
| <kbd>F4</kbd> | Run to cursor | カーソル行まで一気に進めて止める |
| <kbd>Ctrl</kbd>+<kbd>F2</kbd> | デバッグ強制終了 | 実行を止める |

> [!TIP]
> 停止中に `General registers` ウィンドウで `RAX` を `0` に書き換えたり、`ZF`（Zero Flag）を `0 ⇄ 1` に反転すると、パッチなしでその場の条件分岐を突破できます。

---

### ④ IDAPython 最小レシピ（IDA Pro）

<details>
<summary><b>🐍 クリックして IDAPython 復号・自動パッチのテンプレートを開く</b></summary>

下部バーの `Python>` または <kbd>Shift</kbd>+<kbd>F2</kbd>（`File → Script command...`）から実行します。

```python
import ida_bytes, idc

ea = 0x402040  # または現在位置: idc.get_screen_ea()
enc = ida_bytes.get_bytes(ea, 32)
dec = bytes(b ^ 0x5A for b in enc)
print("Decrypted:", dec)

# IDB上の暗号化コードを直接復号パッチして F5 で読めるようにする場合
for i, b in enumerate(dec):
    ida_bytes.patch_byte(ea + i, b)
```

</details>

---

## ❓ 6. 初心者がハマりやすいポイント Q&A

<details>
<summary><b>Q1. グラフ表示で迷子になった／変な場所に飛んで戻れない</b></summary>

**<kbd>Esc</kbd> キーを連打**すれば直前の位置へ順番に戻れます。グラフの矢印がごちゃごちゃして見づらいときは <kbd>Space</kbd> でテキスト表示へ切り替えましょう。

</details>

<details>
<summary><b>Q2. F5 を押したのにデコンパイルできない／関数が途中で切れている</b></summary>

命令の一部がデータと誤認識されているか、関数境界がずれています。
1. <kbd>Space</kbd> でテキスト表示にする
2. 壊れた範囲を <kbd>U</kbd>（未定義化）
3. 命令の先頭で <kbd>C</kbd>（コード化）
4. 関数の先頭で <kbd>P</kbd>（関数定義）
5. 再度 <kbd>F5</kbd> を押す

</details>

<details>
<summary><b>Q3. GDB と IDA でアドレスがずれてブレークポイントが貼れない</b></summary>

PIE（アドレスランダム化）が有効なため、ベースアドレスが異なっています。
- IDA の **`Edit → Segments → Rebase program...`** でベースを GDB 側（例：`0x555555554000`）に合わせるか、下位オフセット（例：`+0x12ab`）同士で対応させてください。

</details>

<details>
<summary><b>Q4. Strings（Shift+F12）に探している文字列が出ない</b></summary>

- **UTF-16 文字列のケース（Windows バイナリなど）**: Strings ウィンドウ内で右クリック → `Setup...` → **`C-style (16 bits)`** にチェックを入れて再スキャンします。
- **それでも出ないケース**: 実行時にスタック上で1文字ずつ構築（Stack Strings）されているか暗号化されているため、`Imports` や暗号定数検索（<kbd>Alt</kbd>+<kbd>I</kbd>）から追います。

</details>

<details>
<summary><b>Q5. 配列の後半が v5, v6 のようにバラバラの変数になって見づらい</b></summary>

擬似コード上で配列先頭の変数（`v4` 等）にカーソルを合わせて <kbd>Y</kbd> を押し、**`uint8_t buf[64]` のように明示的に配列型へ書き換える**と 1 つの綺麗な配列へ統合されます。

</details>

