# import numpy as np
# import re
# from collections import OrderedDict
# import functools
import math
import numpy as np
from PIL.ImageChops import offset


def read_input(day=6, test: bool = False):
    if test:
        path = "inputs/test_day" + str(day) + ".txt"
        print("running on test input day " + str(day))
    else:
        path = "inputs/day" + str(day) + ".txt"
        print("running day " + str(day))
    with open(path, "r") as file:
        return file.read().strip().splitlines()


def build_grid():
    instruction_manual = read_input(day=6, test=False)
    edges = dict()
    for line in instruction_manual:
        first_light_id, connected_light_ids  = line.split('-')
        connected_light_ids = [int(i) for i in connected_light_ids.split(',')]
        first_light_id = int(first_light_id)
        if first_light_id not in edges.keys():
            edges[first_light_id] = connected_light_ids
        else:
            edges[first_light_id] += connected_light_ids
        for connected_light_id in connected_light_ids:
            if connected_light_id not in edges.keys():
                edges[connected_light_id] = [first_light_id]
            else:
                edges[connected_light_id].append(first_light_id)

    # build grid
    n = int(math.sqrt(len(edges.keys())))
    id_grid = np.zeros((n, n), dtype=int)

    for i, edge in edges.items():
        if len(edge) == 2:
            start_id = i
            next_id = edge[0]
            break

    current_id = start_id
    seen = set()
    #build to row:
    for cols in range(n):
        id_grid[0, cols] = current_id
        seen.add(current_id)
        current_id = next_id
        for j in edges[current_id]:
            if j not in seen and len(edges[j]) < 4:
                next_id = j

    # build remaining rows
    for rows in range(1, n):
        for cols in range(n):
            current_top_id = id_grid[rows - 1, cols]
            for j in edges[current_top_id]:
                if j not in seen:
                    id_grid[rows, cols] = j
                    seen.add(j)
    return id_grid


def part1():
    id_grid = build_grid()
    n = id_grid.shape[0]
    return id_grid[n // 2, n // 2]


def part2():
    id_grid = build_grid()
    coordinates1 = np.array([47,30])
    coordinates2 = np.array([29,59])
    coordinates3 = np.array([56,35])

    #test
    # coordinates1 = np.array([11,20])
    # coordinates2 = np.array([10,22])
    # coordinates3 = np.array([12,20])

    true_direction_vector1 = coordinates2 - coordinates1
    true_direction_vector2 = coordinates3 - coordinates1

    id1_coordinates = np.transpose(np.where(id_grid == 1)).flatten()
    id2_coordinates = np.transpose(np.where(id_grid == 2)).flatten()
    id3_coordinates = np.transpose(np.where(id_grid == 3)).flatten()

    direction_vector1 = id2_coordinates - id1_coordinates
    direction_vector2 = id3_coordinates - id1_coordinates

    # find correct orientation
    i = 0
    while not np.array_equal(true_direction_vector1, direction_vector1) and not np.array_equal(true_direction_vector2, direction_vector2):
        i += 1
        if i == 4:
            id_grid = np.transpose(id_grid)
        id_grid = np.rot90(id_grid)

        id1_coordinates = np.transpose(np.where(id_grid == 1)).flatten()
        id2_coordinates = np.transpose(np.where(id_grid == 2)).flatten()
        id3_coordinates = np.transpose(np.where(id_grid == 3)).flatten()

        direction_vector1 = id2_coordinates - id1_coordinates
        direction_vector2 = id3_coordinates - id1_coordinates

    # add difference to origin
    id2026_coordinates = np.transpose(np.where(id_grid == 2026)).flatten()
    id1_coordinates = np.transpose(np.where(id_grid == 1)).flatten()
    difference = coordinates1 - id1_coordinates
    location = id2026_coordinates + difference
    return str(location)[1:-1].replace(' ',',')



if __name__ == "__main__":
    print(part2())