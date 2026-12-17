# ==========================================================
# 【Python3】標準入力の書き方に困ったらこちら！
# 
# 「入力される値」の取得方法一覧（Python）
# https://paiza.jp/pages/works/cheatsheet/stdin_python
# ==========================================================
# ここからコードを書き始めてください
n = int(input())
print(n+1)
m = int(input())
print(m+1)
for i in range(n):
    array1 = list(map(int,input().split()))
    for num in array1:
        print(num+1)
# print("XXXXXX")