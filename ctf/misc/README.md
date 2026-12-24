# 解いた問題
・[2026_11](./2026_11/)

・[2026_12](./2026_12/)


# CTF Misc 分野 ツール＆使い方チートシート

CTF（Capture The Flag）の **Misc（その他・総合）** 分野で頻出するツールをジャンル別に整理し、**特に使用頻度が高い最重要ツールについては具体的なコマンド例・操作手順・見どころ**まで解説したリファレンスです。

---

## 目次

- [解いた問題](#解いた問題)
- [CTF Misc 分野 ツール＆使い方チートシート](#ctf-misc-分野-ツール使い方チートシート)
  - [目次](#目次)
  - [1. 問題を受け取ったときの初動フロー](#1-問題を受け取ったときの初動フロー)
  - [2. 特によく使う最重要ツールの詳細な使い方](#2-特によく使う最重要ツールの詳細な使い方)
    - [2.1 初動4点セット（`file` / `strings` / `xxd` / `exiftool`）](#21-初動4点セットfile--strings--xxd--exiftool)
      - [見どころ・コツ](#見どころコツ)
    - [2.2 `binwalk`（埋め込みファイル検出・展開）](#22-binwalk埋め込みファイル検出展開)
      - [つまずきやすいポイントと対処法](#つまずきやすいポイントと対処法)
    - [2.3 CyberChef（エンコード・変換の万能ツール）](#23-cyberchefエンコード変換の万能ツール)
      - [基本の使い方（画面の3ペイン構成）](#基本の使い方画面の3ペイン構成)
      - [実戦で効く定番レシピ](#実戦で効く定番レシピ)
    - [2.4 画像ステガノ（Aperi'Solve / `zsteg` / `steghide` / `stegseek`）](#24-画像ステガノaperisolve--zsteg--steghide--stegseek)
      - [① まずは一括解析：Aperi'Solve（Web）](#-まずは一括解析aperisolveweb)
      - [② PNG / BMP の定番：`zsteg`](#-png--bmp-の定番zsteg)
      - [③ JPEG / BMP / WAV の定番：`steghide` と `stegseek`](#-jpeg--bmp--wav-の定番steghide-と-stegseek)
      - [④ PNG の破損・高さ改ざんチェック：`pngcheck`](#-png-の破損高さ改ざんチェックpngcheck)
    - [2.5 Wireshark \& `tshark`（パケット解析）](#25-wireshark--tsharkパケット解析)
      - [Wireshark（GUI）で最初にやる4ステップ](#wiresharkguiで最初にやる4ステップ)
      - [`tshark`（CLI）でスクリプト連携・高速抽出](#tsharkcliでスクリプト連携高速抽出)
    - [2.6 Audacity（音声のスペクトログラム・波形解析）](#26-audacity音声のスペクトログラム波形解析)
      - [基本のチェック手順](#基本のチェック手順)
    - [2.7 John the Ripper（`*2john`）＆ Hashcat（パスワード解析）](#27-john-the-ripper2john-hashcatパスワード解析)
      - [John the Ripper の実戦3ステップ](#john-the-ripper-の実戦3ステップ)
      - [Hashcat（GPU による超高速解析）](#hashcatgpu-による超高速解析)
    - [2.8 `nc` \& Python（対話サーバー・自動化スクリプト）](#28-nc--python対話サーバー自動化スクリプト)
      - [Step 1: まず手動でプロトコルを確認する](#step-1-まず手動でプロトコルを確認する)
      - [Step 2: Python で自動化する（`pwntools` 版 / 標準 `socket` 版）](#step-2-python-で自動化するpwntools-版--標準-socket-版)
  - [3. ジャンル別ツール一覧（クイックリファレンス）](#3-ジャンル別ツール一覧クイックリファレンス)
    - [ファイル初動調査・カービング](#ファイル初動調査カービング)
    - [エンコード・古典暗号・テキストステガノ・Esolang](#エンコード古典暗号テキストステガノesolang)
    - [画像解析・ステガノグラフィ](#画像解析ステガノグラフィ)
    - [QR コード・バーコード](#qr-コードバーコード)
    - [音声解析](#音声解析)
    - [パケット解析（PCAP）](#パケット解析pcap)
    - [アーカイブ・パスワード解析](#アーカイブパスワード解析)
    - [ディスク・メモリフォレンジック](#ディスクメモリフォレンジック)
    - [OSINT（公開情報調査）](#osint公開情報調査)
  - [4. よく出るマジックバイト早見表](#4-よく出るマジックバイト早見表)
  - [5. Linux（Ubuntu / WSL2 / Kali）向け導入コマンド例](#5-linuxubuntu--wsl2--kali向け導入コマンド例)
  - [6. 参考リソース](#6-参考リソース)

---

## 1. 問題を受け取ったときの初動フロー

Misc は「まず正体を見抜く」ことが最重要です。渡されたものの種類に応じて、以下の順番で機械的に確認します。

```text
[ファイルが渡された]
  └─▶ file → strings → exiftool → binwalk → xxd (先頭/末尾確認)
       ├─ 画像 (PNG/JPG/BMP/GIF) ──▶ Aperi'Solve / zsteg / steghide / pngcheck
       ├─ 音声 (WAV/MP3/OGG)     ──▶ Audacity (スペクトログラム) / DTMF / steghide
       ├─ 通信ログ (PCAP/PCAPNG)  ──▶ Wireshark / tshark (TCP Stream / Export Objects)
       ├─ パスワード付ZIP/PDF等   ──▶ *2john + john / hashcat / bkcrack
       └─ ディスク・メモリダンプ   ──▶ Sleuth Kit (mmls/fls/icat) / Volatility 3

[文字列・記号・謎のテキストが渡された]
  └─▶ CyberChef (Magic) → dCode.fr → ゼロ幅文字 / Esolang (Brainfuck等) を疑う

[接続先 (HOST:PORT) が渡された]
  └─▶ nc HOST PORT で手動挙動確認 → Python (socket / pwntools) で自動探索
```

---

## 2. 特によく使う最重要ツールの詳細な使い方

### 2.1 初動4点セット（`file` / `strings` / `xxd` / `exiftool`）

**いつ使う？**: どんなファイル問題でも**最初の30秒で必ず全部実行**します。

```bash
# 1. 拡張子に騙されず本来のファイル形式を確認する
file suspicious

# 2. バイナリ内に埋め込まれた可読文字列を抽出してフラグ形式を検索する
strings -n 6 suspicious | grep -iE 'flag|ctf|alpaca|pico|http'

# Windows由来のファイル（UTF-16LE）に隠れた文字列も探す場合
strings -e l -n 6 suspicious | grep -iE 'flag|ctf'

# 3. 16進ダンプで先頭（マジックバイト）と末尾（IEND / FFD9 以降の追記データ）を確認
xxd suspicious | head -n 20
xxd suspicious | tail -n 20

# 4. メタデータ（作成者・コメント・GPS・隠れたカスタムタグ）をすべて確認
exiftool -a -u -g1 suspicious
```

#### 見どころ・コツ
- **`exiftool -a -u -g1`**:
  - `-a`: 重複タグも省略せず表示
  - `-u`: 未知（独自定義）のタグも表示
  - `-g1`: カテゴリごとに見やすくグループ化
  - `Comment`、`Artist`、`XPComment`、`GPS Position` に Base64 や座標が隠されているのが定番です。
- **`xxd` の末尾確認**: PNG の終端マーカー `IEND`（`49 45 4e 44 ae 42 60 82`）や JPEG の終端 `ff d9` の**後ろにテキストや別ファイルが連結**されているケースが非常に多くあります。

---

### 2.2 `binwalk`（埋め込みファイル検出・展開）

**いつ使う？**: 画像・バイナリ・ファームウェアの中に、別の ZIP や画像・テキストがくっついている（ファイル連結・ポリグロット）ときに使います。

```bash
# 1. 埋め込まれているファイル種別とオフセット位置を一覧表示
binwalk target.png

# 2. 見つかったファイルを自動抽出（_target.png.extracted/ に展開される）
binwalk -e target.png

# 3. 展開された中身の中にさらにファイルがある場合、再帰的にすべて展開（-M: Matryoshka）
binwalk -Me target.png

# 4. エントロピー解析（急激にエントロピーが高い区間＝暗号化・圧縮データの存在を推測）
binwalk -E target.bin
```

#### つまずきやすいポイントと対処法
- **誤検知（False Positive）に注意**: JPEG の圧縮データなどランダム性の高い領域で、偶然別形式のヘッダに一致して誤検知されることがあります。
- **自動でうまく展開できないときは `dd` で手動切り出し**:
  `binwalk` の結果で `123456 0x1E240 Zip archive data` のようにオフセット（10進数 `123456`）が分かったら、以下のように後ろだけ切り出します。
  ```bash
  dd if=target.png of=hidden.zip bs=1 skip=123456
  ```

---

### 2.3 CyberChef（エンコード・変換の万能ツール）

**URL**: https://gchq.github.io/CyberChef/（ブラウザ上で完結・オフライン動作）

**いつ使う？**: Base64 / Base32 / Base58 / Base85 / Hex / URLエンコード / ROT13 / XOR / gzip圧縮などが何重にも重なったデータや、種類不明の文字列を解読するときに使います。

#### 基本の使い方（画面の3ペイン構成）
1. **左ペイン（Operations）**: 使いたい変換処理をドラッグ＆ドロップで中央へ並べる。
2. **中央ペイン（Recipe）**: 並べた変換が上から順に自動適用される（複数段つなげてパイプライン化できる）。
3. **右ペイン（Input / Output）**: 上の `Input` に問題の文字列やファイルを貼り付けると、下の `Output` に即座に変換結果が出る。

#### 実戦で効く定番レシピ
| 状況 | 使う Operation（操作名） | コツ |
| :--- | :--- | :--- |
| 何のエンコードか分からない | **`Magic`** | 自動でエンコード種別を総当たり推定。`Intensive mode` を ON にするとさらに深掘りできる |
| Base64 / Base32 / Hex | `From Base64` / `From Base32` / `From Hex` | Base64 が文字化けするときは alphabet（URL-safe 等）やパディングを確認 |
| 10進/2進/8進の羅列 | `From Decimal` / `From Binary` / `From Charcode` | 区切り文字（Space / Comma など）を合わせる |
| シーザー暗号・ROT系 | `ROT13`（Amount を 1〜25 で変更） / `ROT47` | 数字や記号までずれているときは `ROT47` |
| 単一バイト XOR | `XOR Brute Force` | `Sample length` を調整し、`Crib` に `flag{` などの既知文字列を入れると即ヒットする |
| バイナリ出力の正体確認 | `Detect File Type` / `Render Image` | デコード結果が画像や ZIP ならそのまま表示・保存できる |

---

### 2.4 画像ステガノ（Aperi'Solve / `zsteg` / `steghide` / `stegseek`）

画像の形式（**PNG/BMP** か **JPEG** か）で最初に使うツールを切り替えます。

#### ① まずは一括解析：Aperi'Solve（Web）
- 画像をアップロードするだけで、`zsteg`・`steghide`・`exiftool`・`binwalk`・`strings`・各色チャンネル（R/G/B/Alpha）と全ビットプレーンの可視化を一気に実行してくれます。
- **見どころ**: 画面に表示される `Red 0` / `Green 0` / `Blue 0`（LSB プレーン）や `Alpha` チャンネルに、うっすら文字や QR コードが浮かび上がることがあります。

#### ② PNG / BMP の定番：`zsteg`
PNG / BMP の LSB（最下位ビット）ステガノグラフィを自動総当たりします。

```bash
# 全パターン（LSB/MSB、RGB/RGBA、縦横スキャン順）を網羅チェック
zsteg -a image.png

# 見つかった特定チャンネル（例: b1,rgb,lsb,xy）の生データを抽出して保存
zsteg -E "b1,rgb,lsb,xy" image.png > extracted.bin
```

#### ③ JPEG / BMP / WAV の定番：`steghide` と `stegseek`
JPEG は非可逆圧縮のため LSB ではなく `steghide` 等の専用ツールで埋め込まれることが定番です。

```bash
# 埋め込みデータの情報確認（パスフレーズが空のケースも多いためまず Enter だけ押す）
steghide info image.jpg

# パスフレーズが分かっている（または空の）場合に抽出
steghide extract -sf image.jpg
steghide extract -sf image.jpg -p ""

# パスフレーズが分からない場合：stegseek で超高速に辞書攻撃（秒間数百万試行）
stegseek image.jpg /usr/share/wordlists/rockyou.txt
```

#### ④ PNG の破損・高さ改ざんチェック：`pngcheck`
PNG の高さ（`IHDR` チャンクの Height 値）が意図的に小さく書き換えられ、画像の下半分にフラグが隠されている問題は超頻出です。

```bash
# チャンク構造と CRC エラーを確認（高さ改ざんがあると CRC mismatch やサイズ不整合が出やすい）
pngcheck -vtp7f image.png
```

---

### 2.5 Wireshark & `tshark`（パケット解析）

**いつ使う？**: `.pcap` / `.pcapng` ファイルが渡されたときに使います。

#### Wireshark（GUI）で最初にやる4ステップ
1. **全体像を掴む**: メニュー `統計 (Statistics)` → `プロトコル階層 (Protocol Hierarchy)` で、どのプロトコル（HTTP / DNS / FTP / USB / ICMP 等）が流れているか確認する。
2. **会話の中身を読む**: 怪しいパケットを右クリック → `追跡 (Follow)` → `TCP ストリーム (TCP Stream)`（または `UDP` / `HTTP`）で、やり取りをテキストとして一気に読む。
3. **転送ファイルを取り出す**: メニュー `ファイル (File)` → `オブジェクトをエクスポート (Export Objects)` → `HTTP` / `SMB` / `FTP-DATA` 等から、通信中に送受信された画像や ZIP を丸ごと保存する。
4. **表示フィルタで絞り込む**:
   - `http || ftp || dns`（Web・ファイル転送・DNS だけ表示）
   - `http.request.method == "POST"`（ログインやデータ送信だけ確認）
   - `tcp contains "flag"` / `frame contains "Alpaca"`（パケット全体からキーワード検索）
   - `icmp`（Ping のペイロードにデータが分割送信されている定番パターン）

#### `tshark`（CLI）でスクリプト連携・高速抽出
```bash
# プロトコル階層サマリをターミナルで確認
tshark -r cap.pcap -q -z io,phs

# HTTP で転送されたファイルを out/ へ一括抽出
tshark -r cap.pcap --export-objects http,out/

# HTTP リクエスト先（ホスト名とパス）だけ一覧出力
tshark -r cap.pcap -Y 'http.request' -T fields -e http.host -e http.request.uri

# DNS クエリ名だけ抽出（DNS トンネリングでサブドメインに Hex/Base64 が埋まっている問題向け）
tshark -r cap.pcap -Y 'dns.flags.response == 0' -T fields -e dns.qry.name

# USB キーボード入力（HID）のキーコード列を抽出
tshark -r cap.pcap -Y 'usb.transfer_type == 1' -T fields -e usb.capdata > hid.txt
```

---

### 2.6 Audacity（音声のスペクトログラム・波形解析）

**いつ使う？**: `.wav` / `.mp3` / `.ogg` / `.flac` などの音声ファイルが渡されたときに使います。

#### 基本のチェック手順
1. **スペクトログラム表示（最優先！）**:
   - Audacity で音声を開き、左側のトラック名横の `▼`（メニュー）→ **「スペクトログラム (Spectrogram)」** に切り替える。
   - 周波数軸に**文字や絵（フラグそのもの）が描かれている**のが超定番です。
   - 見づらい場合は、トラックメニュー →「スペクトログラム設定」で**最大周波数（Max Frequency）**を `8000 Hz` や `22000 Hz` に上げたり、ウィンドウサイズを調整します。
2. **聴覚トリックの確認**:
   - 早送り／スロー再生に聞こえる → `エフェクト` → `速度とピッチの変更`
   - 逆さまに聞こえる → `エフェクト` → `リバース（前後反転）`
   - 音量が極端に小さい／ノイズに埋もれている → `正規化 (Normalize)`
3. **ステレオ差分確認**:
   - トラックメニュー → `ステレオトラックを分離` で左（L）と右（R）を別々に見る（片方だけ逆位相にして合算すると隠し音声が浮かぶ問題あり）。
4. **波形を極限まで拡大**:
   - モールス信号（長短のバー）や 0/1 のバイナリ列が波形そのものに現れることがあります。

---

### 2.7 John the Ripper（`*2john`）＆ Hashcat（パスワード解析）

**いつ使う？**: パスワード付き ZIP / RAR / PDF / Office ファイル / SSH 秘密鍵、あるいはハッシュ文字列をクラックするときに使います。

#### John the Ripper の実戦3ステップ
```bash
# Step 1: 保護されたファイルからクラック用のハッシュ文字列を抽出する
zip2john secret.zip > hash.txt
# その他のファイル形式の例:
# rar2john secret.rar > hash.txt
# pdf2john secret.pdf > hash.txt
# office2john doc.docx > hash.txt
# ssh2john id_rsa > hash.txt
# keepass2john db.kdbx > hash.txt

# Step 2: 辞書ファイル（rockyou.txt など）で解析する
john --wordlist=/usr/share/wordlists/rockyou.txt hash.txt

# Step 3: 見つかったパスワードを表示する
john --show hash.txt
```

#### Hashcat（GPU による超高速解析）
```bash
# まずハッシュ形式を判定する
hashid '<ハッシュ文字列>'
# または
nth --text '<ハッシュ文字列>'

# 辞書攻撃（-a 0）: 例は MD5 (-m 0)
hashcat -m 0 -a 0 hash.txt /usr/share/wordlists/rockyou.txt

# マスク攻撃 / 総当たり（-a 3）: ?u=大文字, ?l=小文字, ?d=数字
hashcat -m 0 -a 3 hash.txt '?u?l?l?l?d?d?d?d'
```

| よく使うハッシュ形式 | Hashcat `-m` 番号 |
| :--- | :---: |
| MD5 | `0` |
| SHA-1 | `100` |
| SHA-256 | `1400` |
| NTLM | `1000` |
| bcrypt (`$2*$`) | `3200` |
| JWT (HS256) | `16500` |
| PKZIP / WinZip | `17200`〜`17230` / `13600` |

> **補足（ZipCrypto の既知平文攻撃）**: ZIP の暗号化が AES ではなく旧式の **ZipCrypto** で、中に含まれるファイルの一部（例：PNG ヘッダや共通ファイル）が既知の場合、辞書攻撃ではなく **`bkcrack`** を使うとパスワード不要で直接復号できます。

---

### 2.8 `nc` & Python（対話サーバー・自動化スクリプト）

**いつ使う？**: 「100問連続で計算せよ」「オラクル応答から1文字ずつ特定せよ」「Pyjail を突破せよ」といったネットワーク対話型 Misc 問題で使います。

#### Step 1: まず手動でプロトコルを確認する
```bash
# サーバーへ接続してプロンプトや改行・応答パターンを目で確認する
nc example.ctf.host 12345

# 矢印キーや履歴を使いたいときは rlwrap を噛ませる
rlwrap nc example.ctf.host 12345
```

#### Step 2: Python で自動化する（`pwntools` 版 / 標準 `socket` 版）

**`pwntools` を使う場合（記述が最短でおすすめ）:**
```python
from pwn import remote

io = remote("example.ctf.host", 12345)

io.recvuntil(b"Input: ")      # 指定文字列が来るまで受信
io.sendline(b"hello")         # 改行付きで送信
res = io.recvline()           # 1行受信
print(res.decode())

io.interactive()              # シェル獲得後など手動操作に切り替えたいとき
```

**標準ライブラリ `socket` だけで書く場合:**
```python
import socket

conn = socket.create_connection(("example.ctf.host", 12345), timeout=5)

def recvuntil(target: bytes) -> bytes:
    data = b""
    while target not in data:
        chunk = conn.recv(1)
        if not chunk:
            break
        data += chunk
    return data

recvuntil(b"Input: ")
conn.sendall(b"hello\n")
print(recvuntil(b"\n").decode())
conn.close()
```

**画像処理（`Pillow`）でピクセルデータから画像・QR を再構築する基本例:**
```python
from PIL import Image

img = Image.open("problem.png")
pixels = img.load()
w, h = img.size

# 例: 各ピクセルの R チャンネル最下位ビット (LSB) を取り出す
bits = []
for y in range(h):
    for x in range(w):
        r, g, b = pixels[x, y][:3]
        bits.append(str(r & 1))
```

---

## 3. ジャンル別ツール一覧（クイックリファレンス）

### ファイル初動調査・カービング
| ツール | 用途 |
| :--- | :--- |
| `file` | マジックバイトから真のファイル形式を判定 |
| `strings` | バイナリ中の可読文字列を抽出 |
| `xxd` / `hexdump` | 16進ダンプの確認・編集 |
| `binwalk` | 埋め込みファイルの検出・再帰抽出・エントロピー解析 |
| `foremost` | シグネチャベースのファイル切り出し |
| `exiftool` | 画像・PDF・音声等のメタデータ解析 |

### エンコード・古典暗号・テキストステガノ・Esolang
| ツール / サイト | 用途 |
| :--- | :--- |
| [CyberChef](https://gchq.github.io/CyberChef/) | あらゆるエンコード・圧縮・XOR・変換の連結＆自動推定（Magic） |
| [dCode.fr](https://www.dcode.fr/) | 古典暗号・記号・モールス・換字暗号の自動判定・復号 |
| [quipqiup](https://quipqiup.com/) | 単一換字暗号（Substitution Cipher）の高速自動解読 |
| `stegsnow` | 末尾のスペース・タブ文字を使った空白ステガノの抽出 |
| ゼロ幅文字デコーダ | Unicode ゼロ幅文字（`U+200B` 等）に隠されたテキスト復元 |
| Brainfuck / COW / Whitespace 等 | 記号や空白のみで構成された難解言語（Esolang）の実行環境 |

### 画像解析・ステガノグラフィ
| ツール / サイト | 対象 | 用途 |
| :--- | :--- | :--- |
| Aperi'Solve（Web） | PNG / JPG 等 | `zsteg` / `steghide` / `exiftool` / `binwalk` / ビットプレーン一括解析 |
| `zsteg` | PNG / BMP | LSB・色チャンネル・配列順の全探索 |
| `steghide` / `stegseek` | JPEG / BMP / WAV | パスフレーズ付きステガノ抽出・高速辞書攻撃 |
| StegSolve / [StegOnline](https://stegonline.georgeom.net/upload) | PNG / BMP 等 | RGB・Alpha・ビットプレーン可視化、2画像間 XOR 合成 |
| `pngcheck` / PNGDebugger | PNG | チャンク構造・CRC・サイズ改ざん検査 |
| `outguess` / F5 / SilentEye | JPEG | 特定ステガノ方式の抽出 |
| ImageMagick (`convert`) | 各種画像 | GIF フレーム分解、形式変換、画像合成 |
| [Forensically](https://29a.ch/photo-forensics/) | JPEG 等 | ELA（エラーレベル解析）・ノイズ解析 |

### QR コード・バーコード
| ツール / サイト | 用途 |
| :--- | :--- |
| [QRazyBox](https://merricx.github.io/qrazybox/) | 破損・欠損した QR コードの手動描画・マスク復元・誤り訂正解析 |
| `zbarimg` | 画像から QR / バーコードを CLI で読み取り |
| Python (`Pillow` + `pyzbar`) | 座標やビット列から QR 画像を自動生成・デコード |

### 音声解析
| ツール | 用途 |
| :--- | :--- |
| [Audacity](https://www.audacityteam.org/) | スペクトログラム表示・波形拡大・逆再生・速度変更・チャンネル分離 |
| [Sonic Visualiser](https://www.sonicvisualiser.org/) | 高精細なスペクトログラム・周波数解析 |
| DTMF デコーダ | 電話のプッシュ音（DTMF トーン）から数字列を抽出 |
| WavSteg / DeepSound | WAV/音声ファイルへの埋め込みデータ抽出 |

### パケット解析（PCAP）
| ツール | 用途 |
| :--- | :--- |
| Wireshark | GUI での TCP ストリーム追跡・オブジェクト抽出・フィルタ検索 |
| `tshark` | CLI での一括抽出・フィールド抜き出し・スクリプト連携 |
| A-Packets（Web） | ブラウザ上で手軽に PCAP 概要を可視化 |

### アーカイブ・パスワード解析
| ツール | 用途 |
| :--- | :--- |
| John the Ripper (`*2john`) | ZIP / RAR / PDF / Office / SSH鍵などの辞書解析 |
| Hashcat | GPU を使った高速ハッシュ解析（辞書・マスク攻撃） |
| `hashid` / `name-that-hash` (`nth`) | ハッシュアルゴリズムの自動特定 |
| `bkcrack` | ZipCrypto 暗号化 ZIP に対する既知平文攻撃 |
| [CrackStation](https://crackstation.net/) | 一般的なハッシュの高速オンライン逆引き |

### ディスク・メモリフォレンジック
| ツール | 用途 |
| :--- | :--- |
| The Sleuth Kit (`mmls` / `fls` / `icat`) | ディスクイメージのパーティション確認・削除ファイル復元 |
| [Volatility 3](https://github.com/volatilityfoundation/volatility3) (`vol`) | メモリダンプからのプロセス・コマンド・ファイル・認証情報抽出 |
| Autopsy | GUI 統合ディスクフォレンジックツール |

### OSINT（公開情報調査）
| ツール / サイト | 用途 |
| :--- | :--- |
| Google Lens / Yandex / TinEye | 画像逆検索による撮影場所・元画像の特定 |
| [Wayback Machine](https://web.archive.org/) | 過去の Web ページ・削除済みコンテンツの閲覧 |
| `sherlock` / [WhatsMyName](https://whatsmyname.app/) | ユーザー名から SNS・Web サービスアカウントを横断検索 |
| [crt.sh](https://crt.sh/) / [Shodan](https://www.shodan.io/) | 証明書ログからのサブドメイン調査・公開ホスト検索 |

---

## 4. よく出るマジックバイト早見表

`xxd file | head` で先頭バイトを見た際、拡張子が偽装されていても以下で正体が分かります。

| 先頭バイト（Hex / ASCII） | ファイル形式 |
| :--- | :--- |
| `89 50 4E 47 0D 0A 1A 0A` (`\x89PNG`) | PNG 画像 |
| `FF D8 FF` | JPEG 画像 |
| `47 49 46 38 39 61` (`GIF89a`) | GIF 画像 |
| `42 4D` (`BM`) | BMP 画像 |
| `50 4B 03 04` (`PK..`) | ZIP / DOCX / XLSX / JAR / APK |
| `1F 8B` | gzip 圧縮ファイル |
| `25 50 44 46 2D` (`%PDF-`) | PDF 文書 |
| `7F 45 4C 46` (`\x7fELF`) | Linux 実行ファイル（ELF） |
| `4D 5A` (`MZ`) | Windows 実行ファイル（PE / exe / dll） |
| `52 49 46 46 .... 57 41 56 45` (`RIFF...WAVE`) | WAV 音声ファイル |
| `D4 C3 B2 A1` / `0A 0D 0D 0A` | PCAP / PCAPNG パケットキャプチャ |

---

## 5. Linux（Ubuntu / WSL2 / Kali）向け導入コマンド例

手元の Linux / WSL2 環境に定番 CLI ツールをまとめて入れるときのコマンド例です。

```bash
# 基本・フォレンジック・ネットワーク・画像系
sudo apt update
sudo apt install -y \
  file binutils xxd binwalk foremost exiftool pngcheck \
  steghide tshark wireshark john hashcat \
  sleuthkit zbar-tools imagemagick netcat-openbsd rlwrap \
  ruby python3-pip

# PNG/BMP ステガノ解析（zsteg）
sudo gem install zsteg

# Python ライブラリ（対話自動化・画像処理）
pip install pwntools pillow pyzbar
```

※ `stegseek` や `bkcrack` は各公式 GitHub リリースの `.deb` / バイナリから導入できます。

---

## 6. 参考リソース

- [uppusaikiran/awesome-ctf-cheatsheet](https://github.com/uppusaikiran/awesome-ctf-cheatsheet)
- [devploit/awesome-ctf-resources](https://github.com/devploit/awesome-ctf-resources)
- [apsdehal/awesome-ctf](https://github.com/apsdehal/awesome-ctf)
- [Threekiii/Awesome-CTF](https://github.com/Threekiii/Awesome-CTF)
- [stormyordos/CTF](https://github.com/stormyordos/CTF)
- [CyberChef](https://gchq.github.io/CyberChef/) / [dCode.fr](https://www.dcode.fr/) / [QRazyBox](https://merricx.github.io/qrazybox/)
