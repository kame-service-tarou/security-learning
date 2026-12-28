# Writeup

# 配布されたファイル
・Dockerfile

・server.py

・compose.yaml

# それぞれのファイルの解説

## Dockerfile
```Dockerfile
FROM python:3.14.3
WORKDIR /app
RUN apt-get update && apt-get install -yq socat
COPY server.py .

CMD ["socat", "-T5", "tcp-listen:1337,fork,reuseaddr", "exec:'python server.py'"]
```

・`FROM python:3.14.3`

python 3.14.3 が最初から入っているLinux環境を土台にします。

・`WORKDIR /app`

コンテナ内の作業フォルダを/appに移動する

・`RUN apt-get update && apt-get install -yq socat`

`socat`というツールをインストールします。(`-y`は確認を自動でYes, -qはログ出力を控えめにするオプション)

・`COPY server.py`

手元の`server.py`をコンテナの`/app/server.py`にコピーします。

・`CMD ["socat", "-T5", "tcp-listen:1337,fork,reuseaddr", "exec:'python server.py'"]`

`socat`はネットワーク接続とプログラム標準入出力をつなぐ役割をします。

`-T5`：5秒間データのやり取りがないと自動で切断(タイムアウト)します。

`tcp-listen:1337`：ポート1337番でTCP接続を待ち受けます。

`fork`：接続が来るたびにプロセスを複製し、複数人が同時に接続できるようにします。

`reuseaddr`：サーバー再起動時などに同じポートをすぐ再利用できるようにするおまじない。

`exec:'python server.py'`誰かが接続してきたら`python server.py`を起動し、その入出力をそのままネットワーク越しにやり取りできるようにします。

## compose.ymal
```yaml
services:
  challenge:
    build: .
    restart: unless-stopped
    ports:
      - ${PORT:-1337}:1337
```

・`challenge`

このコンテナの名前

・`build`

同じフォルダにある`Dockerfile`を使ってイメージをビルドする

・`restart: unless-stopped`

自分で止めない限り、エラーで落ちても自動で再起動する。

・`-${PORT:-1337}:1337`

環境変数`PORT`が指定されていればその番号、なければデフォルトで`1337`を使います。
起動すれば自分のPCの`1337`番ポートがコンテナの`1337`番につながります。

## server.py
```python
import time

flag = "Alpaca{????}"
assert len(flag) == 12

for i, c in enumerate(flag):
    print(c, end="", flush=True)
    time.sleep(i)
```
実行すると、flagが表示されるが、enumerate関数によって、flagがリスト化されてから表示されかつ、そのリストの要素はインデックス分時間がたってから表示される。
Dockerfileによると、5秒でタイムアウトになってしまうためすべてが表示されずに終わってしまいます。

# solve.py
```python
```
