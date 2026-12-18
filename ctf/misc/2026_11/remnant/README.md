# Writeup

プログラムの応答から内部の秘密情報を推測する手法をオラクル攻撃という

![alt text](image.png)

サーバーの処理はサーバー側のflagと自分が送信する文字列であるxをzipで対応するバイトを取り出し、xorしてbase64でデコードして、デコードが失敗したらErrorをデコードが成功したら・入力不一致を返します。

# 3つの層で考える

# 1.問題の仕組み

もし先頭```i```文字(``savaed = flag[:i]``)がすでに正しく分かっている状態で、``payload = saved + c``を送ると:

前半の 0 〜 i-1 バイト目はすべて flag[j] ^ flag[j] == 0x00 になり、b64decode に完全に無視されます（有効文字数 0）。
そのため、b64decode が判定するのは末尾の1バイト flag[i] ^ c だけになります。

Error... が返る 
⟺
⟺ flag[i] ^ c が Base64 の64文字（A-Za-z0-9+/）に含まれる

Incorrect... が返る 
⟺
⟺ flag[i] ^ c が Base64 の64文字に含まれない


# 2. 解答のアルゴリズム
1回の送信では特定できませんが、複数の c を試して候補を絞り込むことで1文字に確定できます。

1. flag 自体は b64encode(...) の結果なので、各位置 flag[i] の候補は最初から 65通り（A-Za-z0-9+/=）に限定されます。

2. 位置 i ごとに candidates = set(b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/=") を用意します。

3. テスト文字 c（印字可能ASCIIなど）を選んで saved + bytes([c]) を送信します。

4. 応答に応じて candidates をフィルタリングします：
Error... なら：(cand ^ c) in B64_DATA を満たす cand だけ残す
Incorrect... なら：(cand ^ c) not in B64_DATA を満たす cand だけ残す

5. len(candidates) == 1 になったらその1文字が確定！saved に追加して次の文字へ進みます。

6. 終了条件：flag の長さに達すると saved 自体を送ったときに Correct! が返ります（Base64 なので len(saved) が4の倍数になったタイミングで saved をそのまま送って確認するとスマートです）。

# 3. python socketの観点からの改善ポイント

1. サーバーの input().encode() の制約に注意する

サーバー側はテキスト行として input() で受け取っています。
テスト文字 c に改行（\n, \r）や、UTF-8 として2バイト以上になる文字（0x80 以上）を混ぜると、行が途切れたり UnicodeDecodeError で意図せず Error... になったりします。
送信するテスト文字 c は 印字可能ASCII（0x20〜0x7e） に限定すれば安全です（これで65候補すべてを識別できます）。

2. 通信処理と探索ロジックを関数で分離する
「Input: を待って payload を送り、応答行を返す」部分を1つの関数（例：query(sock, payload)）に切り出すと、探索アルゴリズムの見通しが格段に良くなります。

3. with 文でソケットを確実に閉じる
socket.create_connection((HOST, PORT), timeout=5) を with 文で使うと、途中で例外や break が起きても自動で close() されます。

4. 受信の効率化（任意）

今の recv(1) ループはバッファ境界のバグが起きにくく確実ですが、1文字ずつシステムコールが走ります。
f = sock.makefile("rwb", buffering=0) やバッファ付き読み込みを使うと、改行区切りの応答は readline() でスッキリ書けます（ただし Input: は改行がないので、今の recvuntil のままでも今回の通信量なら十分実用的です）。