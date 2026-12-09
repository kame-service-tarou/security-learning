# Writeup

プログラムの応答から内部の秘密情報を推測する手法をオラクル攻撃という

![alt text](image.png)

サーバーの処理はサーバー側のflagと自分が送信する文字列であるxをzipで対応するバイトを取り出し、xorしてbase64でデコードして、デコードが失敗したらErrorをデコードが成功したら・入力不一致を返します。

## ErrorとIncorrectが発生する条件
```c
base64では以下の64種類の文字が使用される
ABCDEFGHIJKLMNOPQRSTUVWXYZ
abcdefghijklmnopqrstuvwxyz
0123456789+/

```

