
def main():
    with open('input.txt', 'r') as f:
        map = f.read().splitlines()

    p2 = True

    def show_square(edges: frozenset[tuple[int, int]], n: int):
        m = [["."]*n for _ in range(n)]
        for e in edges:
            m[e[0]][e[1]] = "#"

        for r in m:
            print("".join(r))

    def P1():
        res = 0

        for i, row in enumerate(map):
            for j, cell in enumerate(row):
                if cell != '#':
                    continue
                for j2 in range(j+1, len(row)):
                    if map[i][j2] == '#':
                        delta = j2 - j
                        i2 = i + delta
                        if i2 < len(map) and map[i2][j] == '#' and map[i2][j2] == '#':
                            res +=1
        return res

    def P2():
        res = 0
        anchor_list = [(i, j) for i, row in enumerate(map) for j, cell in enumerate(row) if cell == '#']                   
        anchors = set(anchor_list)

        for idx, anchor1 in enumerate(anchor_list):
            for anchor2 in anchor_list[idx + 1:]:
                i, j = anchor1
                i2, j2 = anchor2
                
                di = i2 - i
                dj = j2 - j

                if di < 0 or dj < 0: continue

                i3, j3 = i-dj, j+di
                i4, j4 = i2-dj, j2+di
                
                if (i3, j3) in anchors and (i4, j4) in anchors:
                    if di == 0 or dj == 0:
                        res += 0.5
                    else: res +=1

        return int(res)

    res = P2() if p2 else P1()
    print(res)

if __name__ == "__main__":
    main()