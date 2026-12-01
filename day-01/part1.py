from typing import List

def read_file(path: str) -> List[int]:
    """routine to read all IDs from .txt file"""
    with open(path, "r") as encoding:
        input_IDs = encoding.read().split("\n")
        return [int(id) for id in input_IDs]

def top3_ids(input_list: List[int]) -> int:
    freq_map = {}
    for i in input_list:
        if i in freq_map.keys():
            freq_map[i]+=1
        else:
            freq_map[i]=1
    freq = [(id, count) for id, count in zip(freq_map.keys(), freq_map.values())]
    freq.sort(key=lambda x: -x[1])
    mul = 1
    for i in freq[:3]:
        mul *= i[0]
    return mul

if __name__ == "__main__":
    # sample test case
    sample = read_file("sample.txt")
    print(top3_ids(sample))

    # actual test case
    input = read_file("input.txt")
    print(top3_ids(input))
