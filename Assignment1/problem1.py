def solve(s):
    n = len(s)
    seen = set()
    l = current = ans = 0

    for r in range(2 * n):
        c = s[r % n]

        while c in seen or r - l + 1 > n:
            seen.remove(s[l % n])
            rent -= ord(s[l % n]) - 96
            l += 1

        seen.add(c)
        current += ord(c) - 96
        ans = max(ans, current)

    print(ans)

s = input()
solve(s)