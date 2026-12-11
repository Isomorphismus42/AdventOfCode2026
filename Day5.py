# import numpy as np
# import re
# from collections import OrderedDict
# import functools
# import math

def read_input(day=5, test: bool = False):
    if test:
        path = "inputs/test_day" + str(day) + ".txt"
        print("running on test input day " + str(day))
    else:
        path = "inputs/day" + str(day) + ".txt"
        print("running day " + str(day))
    with open(path, "r") as file:
        return file.read().strip().splitlines()


def parse_instructions(buttons):
    instructions = dict()
    for button in buttons:
        if button.find('*') != -1:
            instructions['*'] = instructions.get('*', []) + [int(button[2])]
        elif button.find('/') != -1:
            instructions['/'] = instructions.get('/', []) + [int(button[2])]
        elif button.find('->') != -1:
            instructions['->'] = instructions.get('->', []) + [(int(button[1]),int(button[4]))]
        elif button.find('oct') != -1:
            instructions['oct'] = [True]
        elif button.find('bksp') != -1:
            instructions['bksp'] = [True]
        else:
            instructions['+'] = instructions.get('+', []) + [int(button[1])]
    return instructions


def execute_instruction(instruction, input, value, seen, queue, limit=False):
    return_results = list()
    if instruction == '*':
        result = input * value
    elif instruction == '/':
        result = input // value
    elif instruction == '->':
        result = str(input).replace(str(value[0]), str(value[1]))
        result = int(result)
    elif instruction == 'oct':
        result = int(oct(input)[2:])
    elif instruction == 'bksp':
        result = str(input)[:-1]
        if result == '':
            result = '0'
        result = int(result)
    else: # appending
        if input == 0:
            result = value
        else:
            result = str(input) + str(value)
            result = int(result)

    if limit and result > 9999:
        return []

    if result not in seen:
        seen.add(result)
        queue.append(result)
        return_results.append(result)
    return return_results


def part1():
    buttons = read_input(test = False)[0].split(' ')
    instructions = parse_instructions(buttons)
    start = 0
    seen = {start}
    queue = [start]
    new_queue = []
    reachable_numbers = [0]
    for counter in range(3):
        while queue:
            q = queue.pop(0)
            for instruction, values in instructions.items():
                for value in values:
                    reachable_numbers = reachable_numbers + execute_instruction(instruction, q, value, seen, new_queue)
        queue = new_queue
        new_queue = []

    return sum(reachable_numbers)


def part2():
    buttons = read_input(test=False)[0].split(' ')
    instructions = parse_instructions(buttons)
    start = 0
    seen = {start}
    queue = [start]
    new_queue = []
    reachable_numbers = [0]
    while queue:
        while queue:
            q = queue.pop(0)
            for instruction, values in instructions.items():
                for value in values:
                    reachable_numbers = reachable_numbers + execute_instruction(instruction, q, value, seen, new_queue, limit=True)
        queue = new_queue
        new_queue = []

    return sum(reachable_numbers)



if __name__ == "__main__":
    print(part2())