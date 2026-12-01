# import numpy as np
# import re
from collections import OrderedDict
# import functools
# import math

def read_input(day: int, test: bool = False):
    if test:
        path = "inputs/test_day" + str(day) + ".txt"
        print("running on test input day " + str(day))
    else:
        path = "inputs/day" + str(day) + ".txt"
        print("running day " + str(day))
    with open(path, "r") as file:
        return file.read().strip().splitlines()


def part1():
    container_IDs = read_input(1)
    quantity = dict()
    for container_ID in container_IDs:
        container_ID = int(container_ID)
        if container_ID not in quantity:
            quantity[container_ID] = 1
        else:
            quantity[container_ID] += 1

    quantity_sorted = OrderedDict(sorted(quantity.items(), key=lambda x: x[1]))
    return quantity_sorted.popitem()[0] * quantity_sorted.popitem()[0] * quantity_sorted.popitem()[0]


def part2():
    container_IDs = read_input(1)
    quantity = dict()
    for container_ID in container_IDs:
        container_ID = int(container_ID)
        if container_ID not in quantity:
            quantity[container_ID] = 1
        else:
            quantity[container_ID] += 1

    quantity_sorted = OrderedDict(sorted(quantity.items(), key=lambda x: x[1], reverse=True))
    return quantity_sorted.popitem()[0] * quantity_sorted.popitem()[0] * quantity_sorted.popitem()[0]


if __name__ == "__main__":
    print(part2())
