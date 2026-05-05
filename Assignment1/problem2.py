
def solve(n, a, k):
    if k == 0:
        return 0 if len(set(a)) == 1 else -1
    
    r = a[0] % k
    for x in a:
        if x % k != r:
            return -1
    
    a = sorted((x - r) // k for x in a)
    m = a[n // 2]
    
    return sum(abs(x - m) for x in a)


n = int(input())
a = list(map(int, input().split()))
k = int(input())
print(solve(n, a, k))