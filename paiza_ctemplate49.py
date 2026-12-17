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
    array1 = list(map(str,input().split()))
    for data in array1:
        if str.isdecimal(data):
            k = int(data)
            print(k+1)
        else:
            print(data)

array2 = input().split()
for data2 in array2:
    print(data2)