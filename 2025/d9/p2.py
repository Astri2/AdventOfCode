from shapely.geometry import Polygon, box
from tqdm import tqdm

with open("d9/input.txt") as f: lines = f.read().splitlines()

points = [tuple(map(int, line.split(","))) for line in lines]

poly = Polygon(points)
best_rect = None
best_area = 0

for i, (x1, y1) in tqdm(enumerate(points), total=len(points)):
    x1, y1 = points[i]

    for j in range(i+1, len(points)):
        x2, y2 = points[j]

        # Construct rectangle from diagonal endpoints
        xmin, xmax = sorted([x1, x2])
        ymin, ymax = sorted([y1, y2])
        rect = box(xmin, ymin, xmax, ymax)

        # Check if rectangle is completely inside polygon
        if poly.contains(rect):
            area = (abs(xmin-xmax)+1) * (abs(ymin-ymax)+1)
            if area > best_area:
                best_area = area
                best_rect = rect
    
print(best_area)