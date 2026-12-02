# import numpy as np
# import re
# from collections import OrderedDict
# import functools
# import math

def read_input(day=2, test: bool = False):
    if test:
        path = "inputs/test_day" + str(day) + ".txt"
        print("running on test input day " + str(day))
    else:
        path = "inputs/day" + str(day) + ".txt"
        print("running day " + str(day))
    with open(path, "r") as file:
        return file.read().strip().splitlines()


def part1():
    program = read_input()[0]
    sequence = list("roygbv")
    index_dict = {s:i for i, s in enumerate(sequence)}
    last_index = 0

    total_distance = 0
    for instruction in program:
        index = index_dict[instruction]
        if index <= last_index:
            distance = 6 + index - last_index
        else:
            distance = index - last_index
        total_distance += distance
        last_index = index

    return total_distance


def part2():
    program = read_input()[0]
    sequence = list("roygbv")
    count_dict = {s:program.count(s) for s in sequence}
    index_dict = {s:i for i, s in enumerate(sequence)}
    for c in "oygbv":
        if count_dict[c] == 0:
            index_dict.pop(c)

    # start
    color = 'r'
    count_dict["r"] += 1

    total_distance = 0
    for i in range(len(index_dict)):
        total_distance += (count_dict[color] - 1) * 6

        last_index = index_dict.pop(color)
        max_distance = 0
        for c, index in index_dict.items():
            if index <= last_index:
                distance = 6 + index - last_index
            else:
                distance = index - last_index
            if distance > max_distance:
                max_distance = distance
                color = c
        total_distance += max_distance
    return total_distance


if __name__ == "__main__":
    print(part2())