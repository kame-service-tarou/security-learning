# writeup

# ファイルの解説

## Dockerfile
```Dockerfile
FROM python:3.14.2
RUN apt-get update && apt-get install -yq socat
WORKDIR /jail
COPY --chmod=444 flag.txt .
WORKDIR /jail/app
COPY --chmod=444 jail.py .

USER nobody:nogroup

CMD ["socat", "TCP-L:5000,fork,reuseaddr", "EXEC:'python jail.py',stderr"]
```
python3.14.2の公式イメージをベースいします。パッケージ一覧を更新し、TCPポートで待ち受けとプロセス接続に使うsocatを非対話でインストールします。
作業ディレクトリを/jailに移動させ、フラグファイルを/jail/flag.txtにコピーし、権限を全ユーザー読み取り専用にします。作業ディレクトリを/jail/appに変更します。その後スクリプトを/jail/app/jail.pyにコピーし、読み取り専用にします。
実行ユーザーを特権のないnobody:nogroupに落とし、コンテナ内での被害を局所化します。
コンテナ起動時にTCP5000番ポートで待ち受け、接続ごとにpython jail.pyを起動します。forkで複数接続対応reuseaddrで再バインド許可、標準エラー出力も転送。


## compose.yaml
```yaml
services:
  challenge:
    build: .
    restart: unless-stopped
    ports:
      - ${PORT:-1337}:5000
```
challengeという名前のサービスを定義します。カレントディレクトリのDockerfileからイメージをビルドします。手動停止しない限り、クラッシュや再起動時に自動でコンテナを復旧します。
ホスト側のポートをコンテナの5000番ポートへ公開します。

## jail.py
```python
# 🐈️ < gift is in ../flag.txt
import os
os.system(f"cat {input("$ cat ")[:3]}")
```

OSコマンド実行用のOSモジュールを読み込みます。
$catというプロンプトで標準入力を受け取ります。
入力を先頭3文字に切り詰めます。
cat<入力>という文字列を組み立て、os.system()で/bin/sh経由に実行します。

# 考え方
`jail/flag.txt`のflag.txtをカレントディレクトリである`jail/app/jail.py`からflagファイルを開ければいい。
シェルにはcatが渡されます。
なので、コマンドは`cat ../flag.txt`ならよさそうです。
ですがこれでは3文字の文字制限に引っかかりそうです。どうすればいいでしょう

# 解法
ユーザーからの標準入力を受け付けているのはpythonで、そこからシェルに渡される仕組みになっています。
なので、新たにシェルを開くことができれば、標準入力を受け付けるのはシェル自体になるので、pythonの制約を受けることはなさそうです。

解答は`cat ;sh` `cat |sh` `cat &sh`のどれかになりそうです。

一つずつどんな挙動をするか調べます。

## `cat ;sh`

シェルでの解釈は、引数なしのcatを実行し、終了後にshを起動です。

入出力の流れは、まず、前半のcatがEOFまで標準入力を受け続けるため後ろのshに進みません。

## `cat |sh`

シェルでの解釈は、catの標準出力をパイプでshの標準入力へ接続します。

入出力の流れは、catを経由してshへ入力が流れ、shがコマンドとして解釈・実行されます。

## `cat &sh

シェルでの解釈は、catをバックグラウンド起動し、続けてshをフォアグラウンド起動します。

入出力の流れは裏でcatが待機しつつ、表のshがユーザー入力を直接受け取って実行します。