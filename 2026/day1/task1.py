import time
import collections

def parser(filename: str = "data.txt") -> list[int]:
    with open(filename) as file:
        return list(map(int, file.read().split()))

def solver(data: list[int], top_n:int = 3) -> int:
    result = 1
    length = len(data)
    tracker = collections.defaultdict(int)
    buckets = [[] for i in range(length+1)]

    for num in data:
        tracker[num] += 1
    for num, count in tracker.items():
        buckets[count].append(num)
    for i in range(length, -1, -1):
        for j in buckets[i]:
            result *= j
            top_n -= 1
            if top_n == 0:
                return result
    return result

if __name__ == "__main__":
    start_time = time.perf_counter()
    data = parser()
    print(solver(data))
    end_time = time.perf_counter()
    print(f"latency: {end_time - start_time:.6f}s")