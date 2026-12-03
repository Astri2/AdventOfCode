map = [
    [6, 1, 2, 3, 4, 5],
    [5, 6, 1, 2, 3, 4],
    [4, 5, 6, 1, 2, 3],
    [3, 4, 5, 6, 1, 2],
    [2, 3, 4, 5, 6, 1],
    [1, 2, 3, 4, 5, 6]
]

P2 = True

if not P2:
    program = input()
else:
    program = input()

    sorting_map = {'r':0, 'v':1, 'b':2, 'g':3, 'y':4, 'o':5}

    program = ''.join(sorted(program, key=lambda x: sorting_map[x]))



score = 0

letter_to_id = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

current_pos = letter_to_id['r']

for c in program:
    next_pos = letter_to_id[c]
    score += map[current_pos][next_pos]
    print(f"Current: {current_pos}, Next: {next_pos}, Score: {score} (+{map[current_pos][next_pos]})")
    current_pos =next_pos

print(score)
