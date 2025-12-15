

def solution_part1(input, pos):
    count = 0

    for r in input:
        dir = r[0]
        steps =  int(r[1:])

        sign = 1 if dir == 'R' else -1

        pos = (pos + (sign * steps)) % 100
        if pos == 0:
            count += 1

    return count

def solution_part2(input, pos):
    count = 0

    for r in input:
        dir = r[0]
        steps =  int(r[1:])

        sign = 1 if dir == 'R' else -1

        offset = (100 - pos) % 100 if dir == 'R' else pos

        if offset == 0:
            offset = 100 # We need to go 100 steps to hit 0 again
        
        if steps >= offset:
            count += 1 + (steps - offset) // 100 # plus 1, becuase we count for the offset
        
        pos = (pos + (sign * steps)) % 100
        
    return count

def main():
    with open('input.txt', 'r') as f:
        input = f.readlines()
    
    pos = 50

    print('Solution is:', solution_part2(input, pos))

main()
