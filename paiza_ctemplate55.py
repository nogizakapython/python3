# ==========================================================
# 【Python3】標準入力の書き方に困ったらこちら！
# 
# 「入力される値」の取得方法一覧（Python）
# https://paiza.jp/pages/works/cheatsheet/stdin_python
# ==========================================================
# ここからコードを書き始めてください
array1 = list(map(int,input().split()))
for num1 in array1:
    print(num1 + 1)
n = int(input())
print(n+1)
for i in range(n):
    array2 = list(map(int,input().split()))
    for num2 in array2:
        print(num2 + 1)
#print("XXXXXX")