# import numpy as np
# import re
# from collections import OrderedDict
# import functools
import math

def read_input(day=8, test: bool = False):
    if test:
        path = "inputs/test_day" + str(day) + ".txt"
        print("running on test input day " + str(day))
    else:
        path = "inputs/day" + str(day) + ".txt"
        print("running day " + str(day))
    with open(path, "r") as file:
        return file.read().strip().splitlines()


def part1():
    seed, password_start, password_length = read_input(test = False)
    seed = seed.split(' ')[1]
    password_start = int(password_start.split(' ')[2])
    password_length = int(password_length.split(' ')[2])

    n = 1
    s = seed
    while len(s) < password_start + password_length:
        a = s[n-1:2 * n - 1]
        s = s + a[::-1]
        n += 1
    return s[password_start - 1:password_start + password_length - 1]


def part2():
    seed, password_start, password_length = read_input(test = False)
    seed = seed.split(' ')[1]
    password_start = int(password_start.split(' ')[2]) + 100000000000000
    password_length = int(password_length.split(' ')[2])
    l = len(seed)

    def letter_at(index):
        while index > l:
            index_without_seed_offset = index - l
            # with little gauss steps => n * (n + 1) / 2
            steps = (math.isqrt(8 * index_without_seed_offset + 1) - 1) // 2
            if index_without_seed_offset > (steps + 1) * steps // 2:
                steps += 1
            # position in nth intervall
            pos = index_without_seed_offset - (steps - 1) * steps // 2
            # origin position
            index = 2 * steps - pos
        return seed[index - 1]

    s = ""
    for index in range(password_start, password_start + password_length):
        letter = letter_at(index)
        s = s + letter
    return s



if __name__ == "__main__":
    print(part2())