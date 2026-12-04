import numpy as np
# import re
from collections import OrderedDict
# import functools
# import math

def read_input(day=3, test: bool = False):
    if test:
        path = "inputs/test_day" + str(day) + ".txt"
        print("running on test input day " + str(day))
    else:
        path = "inputs/day" + str(day) + ".txt"
        print("running day " + str(day))
    with open(path, "r") as file:
        return file.read().strip().splitlines()


def part1():
    # transformation for easier numpy usage
    matrix = np.array([list(line) for line in read_input(test=False)])
    matrix = np.char.replace(matrix, ".", "0")
    matrix = np.char.replace(matrix, "#", "1").astype(np.int32)

    # save coordinates of possible vertices in dicts for easy and fast access
    possible_vertices_rows_idx = OrderedDict((i, np.nonzero(row)[0]) for i, row in enumerate(matrix))
    possible_vertices_columns_idx = {i: np.nonzero(column)[0] for i, column in enumerate(np.transpose(matrix))}

    # main loop
    squares = 0
    for row, column_idx_array in possible_vertices_rows_idx.items():
        for i, first_column_idx in enumerate(column_idx_array):
            for second_column_idx in column_idx_array[i+1:]:
                length = second_column_idx - first_column_idx
                if row + length >= matrix.shape[0]:
                    continue
                if matrix[row + length, first_column_idx] and matrix[row + length, second_column_idx]:
                    squares += 1

    # solution for rectangles
    # rectangles = 0
    # for row, column_idx_array in possible_vertices_rows_idx.items():
    #     for i, first_column_idx in enumerate(column_idx_array):
    #         for second_column_idx in column_idx_array[i+1:]:
    #             for row_idx in possible_vertices_columns_idx[int(first_column_idx)]:
    #                 if row_idx <= row:
    #                     continue
    #                 if matrix[row_idx, second_column_idx]:
    #                     rectangles += 1
    # print(rectangles)

    return squares


def part2():
    # transformation for easier numpy usage
    matrix = np.array([list(line) for line in read_input(test=False)])
    matrix = np.char.replace(matrix, ".", "0")
    matrix = np.char.replace(matrix, "#", "1").astype(np.int32)

    possible_vertices = np.transpose(np.nonzero(matrix))

    squares  = 0
    row_max, col_max = matrix.shape
    for i, first_vertex in enumerate(possible_vertices):
        for second_vertex in possible_vertices[i+1:]:
            row_difference = second_vertex[0] - first_vertex[0]
            column_difference = second_vertex[1] - first_vertex[1]
            if row_difference > 0 and column_difference >= 0:
                if second_vertex[0] + column_difference >= col_max or first_vertex[1] - row_difference < 0:
                    continue
                if matrix[first_vertex[0] + column_difference, first_vertex[1] - row_difference] and matrix[second_vertex[0] + column_difference, second_vertex[1] - row_difference]:
                    squares += 1
    return squares



if __name__ == "__main__":
    print(part2())