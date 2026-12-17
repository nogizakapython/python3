# ==========================================================
# 【Python3】標準入力の書き方に困ったらこちら！
# 
# 「入力される値」の取得方法一覧（Python）
# https://paiza.jp/pages/works/cheatsheet/stdin_python
# ==========================================================
# ここからコードを書き始めてください
n = int(input())
print(n+1)
for i in range(n):
    array1 = input().split()
    for d in array1:
        try:
            d = int(d)
            print(d+1)
        except:
            print(d)