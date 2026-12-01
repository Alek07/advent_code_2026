import math
from utils.read_input import read_input

def analyze_containers_ids(ids, direction = False):
    ids_count = {}

    for id in ids:
        if int(id) in ids_count:
            ids_count[int(id)] += 1
        else:
            ids_count[int(id)] = 1
    
    sorted_count = dict(sorted(ids_count.items(), key=lambda item: item[1], reverse=direction))

    containers_calculation = math.prod(list(sorted_count.keys())[:3])

    return containers_calculation


def main():
    ids = read_input('./inputs/day1.txt')

    top_3_ids = analyze_containers_ids(ids, True)
    last_3_ids = analyze_containers_ids(ids)

    print(f'Top 3 ids: {top_3_ids}\nLast 3 ids: {last_3_ids}')

if __name__ == "__main__":
    main()