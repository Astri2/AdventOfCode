import re
from collections.abc import Callable
    
def parse_instruction(instruction: str) -> Callable[[int], int]:
    if m := re.match(r'\[(\d)\]', instruction): return lambda value : int(m.group(1)) if value == 0 else 10 * value + int(m.group(1))
    elif m := re.match(r'\[\*(\d)\]', instruction): return lambda value : value * int(m.group(1))
    elif m := re.match(r'\[/(\d)\]', instruction): return lambda value : value // int(m.group(1))
    elif m := re.match(r'\[(\d)->(\d)\]', instruction): return lambda value : int(str(value).replace(str(int(m.group(1))), str(int(m.group(2)))))
    elif m := re.match(r'\[oct\]', instruction): return lambda value : int(oct(value)[2:])
    elif m := re.match(r'\[bksp\]', instruction): return lambda value : value // 10
    else: raise Exception(f"Unknown instruction: {instruction}")

def P1(program):
    instructions = [parse_instruction(instruction) for instruction in program]
    
    unique_values = set()
    for function1 in instructions:
        for function2 in instructions:
            for function3 in instructions:
                unique_values.add(function3(function2(function1(0))))
    return sum(unique_values)
        
def P2(program):
    instructions = [parse_instruction(instruction) for instruction in program]
    
    unique_values = set()
    values_to_explore = [0]

    while values_to_explore:
        value = values_to_explore.pop()

        for function in instructions:
            new_val = function(value)
            if new_val <= 9999 and new_val not in unique_values:
                unique_values.add(new_val)
                values_to_explore.append(new_val)
    
    return sum(unique_values)

def main():
    test = False
    with open('test.txt' if test else 'input.txt', 'r') as f:
        program = f.read().split()

    p2 = True
        
    print(P2(program) if p2 else P1(program))

if __name__ == "__main__":
    main()