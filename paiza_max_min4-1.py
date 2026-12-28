N = int(input())
A = list(map(int, input().split()))

ans = -101
for i in range(N):
    if ans < A[i]:
        ans = A[i]
print(ans)