from typing import List

# repeating pattern
PATTERN = "roygbv"

def read_file(path: str = "input.txt") -> str:
    with open(path, "r") as file:
        return file.read()

def distance(start: str, end: str) -> int:
    """routine to generate distance interval"""
    if start == end:
        return 6
    start_index = PATTERN.index(start)
    end_index = PATTERN.index(end)
    dis = end_index - start_index
    if dis > 0:
        return end_index - start_index
    else:
        return end_index - start_index + 6

if __name__ == "__main__":
    input = read_file()
    input = list(input)
    input.sort(key=lambda char: distance("r", char), reverse=True)
    input = ''.join(input)
    print(input)
    start_pointer = "r"
    total = 0
    for i in input:
        total += distance(start_pointer, i)
        start_pointer = i
    print(total)
