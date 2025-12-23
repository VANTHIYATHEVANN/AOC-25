from collections import defaultdict
from functools import lru_cache

def count_paths_you_out(input_file="input.txt"):
    graph = defaultdict(list)

    with open(input_file) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if ":" not in line:
                continue
            left, right = line.split(":")
            node = left.strip()
            neighbors = right.strip().split()
            graph[node].extend(neighbors)

    start = "you"
    end = "out"

    def dfs(node, visited):
        if node == end:
            return 1

        total = 0
        for nxt in graph[node]:
            if nxt not in visited:
                total += dfs(nxt, visited | {nxt})
        return total

    return dfs(start, {start})

def count_paths_svr_with_dac_fft(input_file="input.txt"):
    graph = defaultdict(list)

    with open(input_file) as f:
        for line in f:
            if ":" not in line:
                continue
            a, b = line.split(":")
            src = a.strip()
            dsts = b.split()
            graph[src].extend(dsts)

    START = "svr"
    END = "out"
    A = "dac"
    B = "fft"

    @lru_cache(None)
    def count_paths(u, target):
        if u == target:
            return 1
        total = 0
        for v in graph[u]:
            total += count_paths(v, target)
        return total

    @lru_cache(None)
    def count_to(u, mid):
        if u == mid:
            return 1
        total = 0
        for v in graph[u]:
            total += count_to(v, mid)
        return total

    paths_svr_dac = count_to(START, A)
    paths_dac_fft = count_to(A, B)
    paths_fft_out = count_paths(B, END)
    order1 = paths_svr_dac * paths_dac_fft * paths_fft_out

    paths_svr_fft = count_to(START, B)
    paths_fft_dac = count_to(B, A)
    paths_dac_out = count_paths(A, END)
    order2 = paths_svr_fft * paths_fft_dac * paths_dac_out

    return order1 + order2



print("p1", count_paths_you_out())
print("p2:", count_paths_svr_with_dac_fft())