import base64
import socket
import string

# Base64のデータ文字（XOR結果がこれに含まれると Error... になる）
b64_data = set((string.ascii_letters + string.digits + "+/").encode())

# flag の各文字の候補（Base64文字 + パディングの '=' で65通り）
characters = set((string.ascii_letters + string.digits + "+/=").encode())

# テスト送信に使う安全な1バイト文字（印字可能ASCII: 0x20〜0x7e）
probes = list(range(0x20, 0x7F))

saved = b""


HOST = "34.170.146.252"
PORT = 43593

# ソケットの作成
connection = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# タイムアウトの設定
connection.settimeout(5)

# サーバーへの接続  
connection.connect((HOST, PORT))

print(f"{HOST}:{PORT}に接続しました")

def recvuntil(target):
    data = b""
    # dataの中にtargetが含まれるまで繰り返す
    while target not in data:
        chunk = connection.recv(1)

        # 空のバイト列が返ってきたら接続が切れているので終了
        if chunk == b"":
            print("接続が切断されました")
            break

        data += chunk

    return data

# Input:を受け取ってからデータをおくり、サーバーの返事を1行受け取る
def send_and_recv(payload):
    recvuntil((b"Input: "))
    connection.sendall(payload + b"\n")
    return recvuntil(b"\n")

# 残っている候補を一番半分に近く分けられるテスト文字を選ぶ関数
def select_probe(candidates):
    best_p = probes[0]
    best_diff = len(candidates) + 1

    for p in probes:
        # テスト文字 p を送ったとき、Error... になる候補が何個あるか数える
        error_count = 0
        for c in candidates:
            if (c ^ p) in b64_data:
                error_count += 1

        # 「Error... になる数」と「ならない数」の差が小さいほど半分に近い
        ok_count = len(candidates) - error_count
        diff = abs(error_count - ok_count)

        # 今まででいちばん半分に近い文字なら記録を更新する
        if diff < best_diff:
            best_diff = diff
            best_p = p


    return best_p

# 1文字ずつ特定していくメインループ
while True:
    # 次の1文字の候補リストを65文字すべてで初期化する
    candidates = list(characters)

    # 候補が1つに絞られるまでテスト送信を繰り返す
    while len(candidates) > 1:
        # いちばん効率よく候補を削れるテスト文字を1つ選ぶ
        p = select_probe(candidates)

        # 確定済みの文字列 saved の後ろにテスト文字 p を1バイト足す
        # （bytes([p]) は数値1つを1バイトのデータに変換する書き方）
        payload = saved + bytes([p])

        # サーバーへ送信して応答を受け取る
        received = send_and_recv(payload)

        print(f"送信: {payload!r} -> 応答: {received!r} (残り候補: {len(candidates)})")

        # 応答の結果に合わせて、条件に合う候補だけを新しいリストに残す
        next_candidates = []
        for c in candidates:
            if b"Error..." in received:
                # Error... なら、XOR結果が Base64文字 に入る候補だけ残す
                if (c ^ p) in b64_data:
                    next_candidates.append(c)
            else:
                # Incorrect... なら、XOR結果が Base64文字 に入らない候補だけ残す
                if (c ^ p) not in b64_data:
                    next_candidates.append(c)

        # 候補リストを絞り込んだ結果に入れ替える
        candidates = next_candidates

    # 万が一候補が0個になったら終了する
    if len(candidates) == 0:
        print("候補が見つかりませんでした")
        break

    # 最後に1つだけ残った候補を取り出して saved に追加する
    found = candidates[0]
    saved += bytes([found])
    print(f"保存: {saved!r}")

    # Base64の文字列は必ず4の倍数文字なので、4文字ごとに正解か確認する
    if len(saved) % 4 == 0:
        received = send_and_recv(saved)

        if b"Correct!" in received:
            print(f"フラグ発見 (Base64): {saved!r}")
            # Base64を元の文字列に戻して表示する
            flag = base64.b64decode(saved).decode()
            print(f"フラグ発見 (元の文字列): {flag}")
            break


# ソケットを閉じる
connection.close()