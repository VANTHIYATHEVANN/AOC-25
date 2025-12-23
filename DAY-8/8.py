import sys
from collections import defaultdict
with open(sys.argv[1], "r") as f:
    data = f.read()

P = []
for line in data.splitlines():
    if not line.strip():
        continue
    x, y, z = [int(v) for v in line.split(',')]
    P.append((x, y, z))

D = []
for i, (x1, y1, z1) in enumerate(P):
    for j, (x2, y2, z2) in enumerate(P):
        if i > j:
            d = (x1 - x2)**2 + (y1 - y2)**2 + (z1 - z2)**2
            D.append((d, i, j))

D.sort()

UF = {i: i for i in range(len(P))}

def find(x):
    if UF[x] != x:
        UF[x] = find(UF[x])
    return UF[x]

def mix(a, b):
    UF[find(a)] = find(b)

connections = 0

for t, (_d, i, j) in enumerate(D):

    if t == 1000:
        SZ = defaultdict(int)
        for x in range(len(P)):
            SZ[find(x)] += 1
        S = sorted(SZ.values())
        print(S[-1] * S[-2] * S[-3])

    if find(i) != find(j):
        connections += 1
        if connections == len(P) - 1:
            print(P[i][0] * P[j][0])
        mix(i, j)