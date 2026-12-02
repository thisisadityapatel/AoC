import time
import collections

def parser(filename: str = "data.txt") -> list[str]:
    with open(filename) as file:
        return list(file.read())

def solver(data: list[str]) -> int:
    mapping = "roygbv"
    max_waypoint = "rvbgyo"
    tracker = collections.Counter(data)
    ch = 'r'
    count = 0
    max_data = []
    for waypoint in max_waypoint:
        max_data.append(waypoint * tracker[waypoint])
    for next_ch in str.join('', max_data):
        p1 = mapping.index(ch)
        p2 = mapping.index(next_ch)
        if p2 < p1:
            count += (len(mapping) - p1) + p2
        elif p2 > p1:
            count += p2 - p1
        else:
            count += len(mapping)
        ch = next_ch
    return count

if __name__ == "__main__":
    start_time = time.perf_counter()
    data = parser()
    result = solver(data)
    end_time = time.perf_counter()
    print(result)
    print(f"latency: {end_time - start_time:.6f}s")