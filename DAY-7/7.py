import sys

filename = sys.argv[1]
with open(filename, "r") as f:
    lines = [line.strip() for line in f]

arrayint = lambda arr: list(int(x) for x in arr)

SLOPE = list(">v<^")
DIR = ((0, 1), (1, 0), (0, -1), (-1, 0))

a = [list(line) for line in lines]
n = len(a)
m = len(a[0])

dp = [[1 if c == 'S' else 0 for c in row] for row in a]
splits = 0

for i in range(n - 1):
    for j in range(m):
        if a[i][j] == '^':
            dp[i+1][j-1] += dp[i][j]
            dp[i+1][j+1] += dp[i][j]
            splits += min(1, dp[i][j])
        else:
            dp[i+1][j] += dp[i][j]

print(splits)
print(sum(dp[-1]))