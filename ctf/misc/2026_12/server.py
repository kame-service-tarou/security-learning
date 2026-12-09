#!/usr/bin/env python3
# -*- coding: utf-8 -*-

THEME = "こんなCTFは嫌だ。どんなCTF？"

CTF_WORDS = [
    "CTF", "フラグ", "FLAG", "Alpaca", "アルパカ", "スコア", "パスワード",
    "Writeup", "問", "ジャンル", "カテゴリ", "競技", "時間", "開始", "終了"
    "pwn", "pwnable", "rev", "reversing", "リバース", "バイナリ", "解析",
    "crypto", "暗号", "復号", "鍵", "RSA", "AES", "web", "SQL", "XSS", "CSRF",
    "forensics", "フォレンジック", "pcap", "Wireshark", "OSINT", "misc",
    "nc", "netcat", "gdb", "pwntools", "ROP", "ASLR", "PIE", "canary",
    "IDA", "Ghidra", "radare2", "strings", "objdump", "solve",
    "exploit", "Exploit", "RCE", "payload", "ペイロード",
    "docker", "Docker", "コンテナ", "shell", "シェル",
]

IYADA_WORDS = [
    "Excel", "エクセル", "パワポ", "PDF", "休", "忘", "落", "重", "遅", "後", "消",
    "規約", "同意", "FAX", "郵送", "紙", "手書き", "省", "炎", "0",
    "ラーメン", "確認", "証", "票", "マイナンバー", "電話", "エナジー",
    "寿司", "メンテ", "障害", "アウト", "コンプラ", "上司", "部長", 
    "課金", "サブスク", "広告", "ガチャ", "罰金", "料", "24", "365",
    "承認", "申請", "却下", "差し戻", "ハンコ", "印", "窓口", "役所",
    "先着", "抽選", "整理券", "行列", "並", "受付", "時間", "ラマ",
]

SENTENCE_WORDS = [
    "が", "で", "した", "いる", "のに", "という", "みたい",
    "して", "してる", "している", "だった", "ない", "なくて",
    "じゃない", "を", "に", "と", "も", "から", "しまう", "なっている",
]

def contains_any(s, words):
    return any(w in s for w in words)

def score(ans):
    if not ans:
        return 0

    sc = 0
    L = len(ans)

    # CTF要素があるか
    if contains_any(ans, CTF_WORDS):
        sc += 3

    # 嫌さがあるか
    if contains_any(ans, IYADA_WORDS):
        sc += 3

    # 文章っぽさがあるか
    if contains_any(ans, SENTENCE_WORDS):
        sc += 2

    # 短すぎ/長すぎはおもんない
    if 12 <= L <= 13:
        sc += 2
    elif 8 <= L <= 18:
        sc += 1
    elif L < 8:
        sc -= 1
    else:
        sc -= 2 + (L - 18)

    return max(0, min(10, sc))

def main():
    print(f"お題：{THEME}")
    print("回答：", end="", flush=True)
    ans = input().strip()
    sc = score(ans)
    print("■" * sc + "□" * (10 - sc), f"{sc}点")
    if sc == 10:
        print("IPPON!")
        print("Alpaca{*** REDACTED ***}")

if __name__ == "__main__":
    main()
