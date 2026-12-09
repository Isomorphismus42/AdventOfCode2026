# import numpy as np
# import re
# from collections import OrderedDict
# import functools
# import math
import numpy as np


def read_input(day=7, test: bool = False):
    if test:
        path = "inputs/test_day" + str(day) + ".txt"
        print("running on test input day " + str(day))
    else:
        path = "inputs/day" + str(day) + ".txt"
        print("running day " + str(day))
    with open(path, "r") as file:
        return file.read().strip().splitlines()

def create_linear_equations(input):
    x_equations = []
    y_equations = []
    locations = set()
    for line in input:
        if line.find("is between") != -1:
            line = line.replace(" is between", "").replace(" and", "")
            line = line.split(" ")
            locations = locations.union(set(line))
            x_equations.append([0, '-2' + line[0], '+1' + line[1], '+1' + line[2]])
            y_equations.append([0, '-2' + line[0], '+1' + line[1], '+1' + line[2]])
        elif line.find("is at") != -1:
            line = line.replace(" is at ", ",")
            line = line.split(",")
            locations.add(line[0])
            x_equations.append([int(line[1]), '+1' + line[0]])
            y_equations.append([int(line[2]), '+1' + line[0]])
        elif line.find("is") != -1:
            line = line.replace(" is ", ",").replace(" from ", ",")
            line = line.split(",")
            locations.add(line[0])
            locations.add(line[3])
            x_equations.append([int(line[1]), '+1' + line[0], '-1' + line[3]])
            y_equations.append([int(line[2]), '+1' + line[0], '-1' + line[3]])
    return x_equations, y_equations, locations


def build_matrix_from_equations(equations, locations):
    n = len(equations)
    m = len(locations)
    matrix_a = np.zeros((n, m))
    matrix_b = np.zeros(n)

    for i, equation in enumerate(equations):
        matrix_b[i] = equation[0]
        for j in equation[1:]:
            matrix_a[i, locations[j[2:]]] = int(j[:2])
    return matrix_a, matrix_b


def part1():
    input = read_input(test=False)
    x_equations, y_equations, locations = create_linear_equations(input)
    locations = {l:k for k, l in enumerate(locations)}
    matrix_a_x, matrix_b_x  = build_matrix_from_equations(x_equations, locations)
    matrix_a_y, matrix_b_y  = build_matrix_from_equations(y_equations, locations)

    x_solution = np.linalg.lstsq(matrix_a_x, matrix_b_x, rcond=None)[0]
    y_solution = np.linalg.lstsq(matrix_a_y, matrix_b_y, rcond=None)[0]

    idx = locations["SHOVEL"]
    shovel = (round(x_solution[idx]), round(y_solution[idx]))
    return shovel


def part2():
    input = read_input(test=False)
    x_equations, y_equations, locations = create_linear_equations(input)
    locations = {l:k for k, l in enumerate(locations)}
    matrix_a_x, matrix_b_x  = build_matrix_from_equations(x_equations, locations)
    matrix_a_y, matrix_b_y  = build_matrix_from_equations(y_equations, locations)

    x_solution = np.linalg.lstsq(matrix_a_x, matrix_b_x, rcond=None)[0]
    y_solution = np.linalg.lstsq(matrix_a_y, matrix_b_y, rcond=None)[0]

    idx = locations["X"]
    X = (round(x_solution[idx]), round(y_solution[idx]))
    return X



if __name__ == "__main__":
    print(part2())