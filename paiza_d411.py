# ==========================================================
# 【Python3】標準入力の書き方に困ったらこちら！
# 
# 「入力される値」の取得方法一覧（Python）
# https://paiza.jp/pages/works/cheatsheet/stdin_python
# ==========================================================
# ここからコードを書き始めてください
a = int(input())
m = int(input())
ans = a * 7 - m
if ans < 0:
    print(0)
else:    
    print(ans)