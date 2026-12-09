import socket
import string

characters = string.ascii_letters + string.digits + "+/="
saved = b""

def predict(): {
    
}

HOST = "34.170.146.252"
PORT = 64099

# ソケットの作成
connection = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# タイムアウトの設定
connection.settimeout(5)

# サーバーへの接続
connection.connect((HOST, PORT))

print(f"{HOST}:{PORT}に接続しました")

# 指定した文字列が届くまで受信する関数
def recvuntil(target):
    data = b""

    while not data.endswith(target):
        chunk = connection.recv(1)

        if not chunk:
            raise ConnectionError("接続が切断されました")

        data += chunk

    return data

while True:

    for c in characters:

        # Input: が届くまで受信
        recvuntil(b"Input: ")

        # 保存済みの文字列に候補を追加
        payload = saved + c.encode()

        # データの送信
        connection.sendall(payload + b"\n")

        # サーバーからの応答を受信
        received = recvuntil(b"\n")

        print(f"送信: {payload!r}")
        print(f"応答: {received!r}")

        if b"Correct!" in received:
            print(f"フラグ発見: {payload}")
            exit()

        if b"Incorrect..." in received:
            saved += c.encode()
            print(f"保存: {saved!r}")
            break

    else:
        print("候補が見つかりませんでした")
        break

print(f"探索結果: {saved!r}")


# ソケットを閉じる
connection.close()