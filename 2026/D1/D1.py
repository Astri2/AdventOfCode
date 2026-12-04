from collections import Counter

with open("input.txt", 'r') as f:
    input = f.read()

isP2 = False

ids = Counter(map(int, input.splitlines()))

ids = sorted(ids.items(), key=lambda x: x[1], reverse=(not isP2))

res = ids[0][0] * ids[1][0] * ids[2][0]

print(res)