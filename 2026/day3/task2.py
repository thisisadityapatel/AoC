import time
import itertools

def parser(filename: str = "data.txt") -> list:
    with open(filename) as file:
        return list(map(lambda x: list(x.strip()), file.readlines()))

def solver(grid: list):
    edges = set()
    squares = set()
    for i in range(len(grid)):
        for j in range(len(grid)):
            if grid[i][j] == '#':
                edges.add((i, j))

    for combination in itertools.combinations(edges, 2):
        point1, point2 = combination
        x1, y1 = point1
        x2, y2 = point2
        # aligned
        if abs(y1 - y2) == abs(x1 - x2):
            point3, point4 = (x2, y1), (x1, y2)
        # not aligned
        else:
            point3 = ((x1 + x2 + y1 - y2)/2, (y1 + y2 + x2 - x1)/2)
            point4 = ((x1 + x2 + y2 - y1)/2, (y1 + y2 + x1 - x2)/2)
        if point3 in edges and point4 in edges:
            squares.add(tuple(sorted([point1, point2, point3, point4])))
    return len(squares)

if __name__ == "__main__":
    start = time.perf_counter()
    grid = parser()
    result = solver(grid)
    end = time.perf_counter()
    print(result)
    print(f"latency: {end-start:.6f}s")