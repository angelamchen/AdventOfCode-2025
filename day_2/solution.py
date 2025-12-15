from dataclasses import dataclass
import time

@dataclass
class Input():
    start: int
    end: int

def check_equal(n1, n2):
    pass

def solution_1(input):
    sum = 0
    for i in input:
        for x in range(i.start, i.end + 1):
            s = str(x)
            l = len(s)
            if l % 2 == 0 and s[:(l // 2)] == s[(l // 2):]:
                sum += int(s)

    return sum


def elems_all_equal(group_size, l, s):
    first = s[0:group_size]
    for i in range(group_size, l, group_size):
        if s[i:i+group_size] != first:
            return False

    return True


def solution_2(inputs):
    sum = 0
    for input in inputs:
        for x in range(input.start, input.end + 1):
            s = str(x)
            l = len(s)
            for group_size in range(1, l // 2 + 1):
                if l % group_size == 0:
                    if elems_all_equal(group_size, l, s):
                        sum += x
                        break

    return sum

            
def main():
    with open('input.txt', 'r') as f:
        input = f.readlines()

    input = input[0].split(',')
    ids = []
    for i in input:
        ranges = i.split('-')
        ids.append(Input(int(ranges[0]), int(ranges[1])))

    print(solution_1(ids))
    print(solution_2(ids))

main()