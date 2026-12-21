# ==========================================================
# 【Python3】標準入力の書き方に困ったらこちら！
# 
# 「入力される値」の取得方法一覧（Python）
# https://paiza.jp/pages/works/cheatsheet/stdin_python
# ==========================================================
# ここからコードを書き始めてください
n = int(input())
array1 = list(map(int,input().split()))
sw = 0
for i in range(1,n):
    y = array1[i-1]
    t = array1[i]
    if y - t >= 10:
        print(i+1)
        sw = 1
        break
if sw == 0:
    print(-1)