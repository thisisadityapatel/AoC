import time

def parser(filename: str = "data.txt") -> list[str]:
    with open(filename) as file:
        return list(file.read())

def solver(data: list[str]) -> int:
    mapping = {
        'r' : 0,
        'o' : 1,
        'y' : 2,
        'g' : 3,
        'b' : 4,
        'v' : 5,
    }
    ch = 'r'
    count = 0
    for next_ch in data:
        p1 = mapping[ch]
        p2 = mapping[next_ch]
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