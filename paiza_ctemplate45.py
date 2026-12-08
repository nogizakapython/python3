# ==========================================================
# 【Python3】標準入力の書き方に困ったらこちら！
# 
# 「入力される値」の取得方法一覧（Python）
# https://paiza.jp/pages/works/cheatsheet/stdin_python
# ==========================================================
# ここからコードを書き始めてください
n,d = map(int,input().split())
print(n+1)
print(d+1)
x,y = map(int,input().split())
print(x+1)
print(y+1)

for i in range(n):
    array1 = list(map(int,input().split()))
    for data in array1:
        print(data + 1)