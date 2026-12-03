with open("d9/input.txt") as f: lines = f.read().splitlines()

points = [tuple(map(int, line.split(","))) for line in lines]

m = 0
for i, p1 in enumerate(points):
    for j in range(i+1, len(points)):
        p2 = points[j]
        dx = abs(p1[0]-p2[0])+1
        dy = abs(p1[1]-p2[1])+1
        m = max(m, dx*dy)
print(m)
