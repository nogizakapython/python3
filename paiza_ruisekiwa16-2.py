array1 = []
n, m, q = map(int, input().split())

# 修正1: N行なので range(n) にする
for i in range(n):
    w_array = list(map(int, input().split()))
    array1.append(w_array)

for j in range(q):
    a, b, c, d = map(int, input().split())
    total_sum = 0  # ループの最初に初期化するとスッキリします

    # 修正2: 外側をN行(range(n))、内側をM列(range(m))にする
    for k in range(n):
        for l in range(m):
            data = array1[k][l]
            if a <= k <= c and b <= l <= d:
                total_sum += data

    print(total_sum)
