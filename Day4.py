# import numpy as np
# import re
# from collections import OrderedDict
# import functools
# import math

def read_input(day=4, test: bool = False):
    if test:
        path = "inputs/test_day" + str(day) + ".txt"
        print("running on test input day " + str(day))
    else:
        path = "inputs/day" + str(day) + ".txt"
        print("running day " + str(day))
    with open(path, "r") as file:
        return file.read().strip().splitlines()


def part1():
    barcodes = read_input(test=False)
    colors = ['r', 'o', 'y', 'g', 'b', 'v']

    def replace_unknown(barcodes, depth):
        if depth == 0:
            return barcodes
        possible_barcodes = set()
        for barcode in barcodes:
            i = barcode.index('?')
            for color in colors:
                barcode = barcode[:i] + color + barcode[i + 1:]
                possible_barcodes.add(barcode)
        return replace_unknown(possible_barcodes, depth - 1)

    total_instructions = 0
    for barcode in barcodes:
        length = len(barcode)

        # handle ? (inefficient)
        number_of_unknown = barcode.count('?')
        possible_barcodes_set = replace_unknown([barcode], number_of_unknown)

        cont = True
        for n in range(1,length + 1):
            if cont:
                for possible_barcode in possible_barcodes_set:
                    instruction = possible_barcode[:n]
                    if (instruction * (length // n + 1))[:length] == possible_barcode:
                        total_instructions += len(instruction)
                        cont = False
                        break
            else:
                break
    return total_instructions


def part2():
    barcode =  ''.join(read_input(test=False))
    length = len(barcode)
    unknown_index_list = list()
    for n, c in enumerate(barcode):
        instruction = barcode[:n + 1]
        if c == '?':
            unknown_index_list.append(n)
        for i in unknown_index_list:
            fill_in = '?'
            j = 0
            while fill_in == '?':
                j += 1
                if (n + 1) * j + i >= length:
                    fill_in = 'r'
                else:
                    fill_in = barcode[(n + 1) * j + i]
            instruction = instruction[:i] + fill_in + instruction[i + 1:]
        for k in range(1, length // (n + 1)):
            compare_string = barcode[k * (n + 1): (k + 1) * (n + 1)]
            for i_s, s in enumerate(compare_string):
                if s == '?':
                    compare_string = compare_string[:i_s] + instruction[i_s] + compare_string[i_s + 1:]
            if compare_string != instruction:
                break
        else:
            k += 1
            compare_string = barcode[k * (n + 1): (k + 1) * (n + 1)]
            for i_s, s in enumerate(compare_string):
                if s == '?':
                    compare_string = compare_string[:i_s] + instruction[i_s] + compare_string[i_s + 1:]
            if compare_string == instruction[:len(compare_string)]:
                return len(instruction)
    return 0



if __name__ == "__main__":
    print(part2())