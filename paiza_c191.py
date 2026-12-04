# ==========================================================
# 【Python3】標準入力の書き方に困ったらこちら！
# 
# 「入力される値」の取得方法一覧（Python）
# https://paiza.jp/pages/works/cheatsheet/stdin_python
# ==========================================================
# ここからコードを書き始めてください

m = int(input())
s = input()
n = int(input())
start_n = 0
start_sn = 0
end_n = m
end_sn = m
s_list = []
array1 = list(map(int,input().split()))
for i in range(n):
    add_s = ""
    b_s = ""
    a_s = ""
    p = array1[i]
    p = int(p / 2)
    start_sn += p
    end_sn -= p
    if i < n -1:
        b_s = s[start_n:start_sn]
        a_s = s[end_sn:end_n]
        add_s = b_s + a_s
    else:
        b_s = s[start_n:end_n]
        add_s = b_s
    s_list.append(add_s)
    start_n = start_sn
    end_n = end_sn
    
for data in s_list:
    print(data)