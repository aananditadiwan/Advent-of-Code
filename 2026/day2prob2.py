file = open('input.txt').read()

input_instruction = list(file)
len_input_instruction = len(input_instruction)

instruction_codes = ['r', 'o', 'y', 'g', 'b', 'v']

total_instructions = 0
current_instruction = 'r'

def calculate_distances(current_instruction):
    distances = {code: 0 for code in instruction_codes}
    for code_index in range(len(instruction_codes)):
        if instruction_codes[code_index] == current_instruction:
            distances[instruction_codes[code_index]] = 6
        else:
            distances[instruction_codes[code_index]] = (code_index - instruction_codes.index(current_instruction))%len(instruction_codes)
    return dict(sorted(distances.items(), key=lambda x: x[1],reverse=True))

def rearrange_input_instruction(input_instruction, current_instruction):
    rearranged = []
    for code in input_instruction:
        if code == current_instruction:
            rearranged.append(code)
            input_instruction.remove(code)
    return rearranged + input_instruction

def count_current_instruction(input_instruction, current_instruction,total_instructions):
    count_current_instruction = input_instruction.count(current_instruction)
    total_instructions += count_current_instruction * len(instruction_codes)
    input_instruction = [code for code in input_instruction if code != current_instruction]
    return total_instructions,input_instruction

def find_next_instruction(current_instruction,input_instruction):
    distances = calculate_distances(current_instruction)

    for key in distances:
        if key in input_instruction:
            return key
    return None

def count_current_to_next_instruction(current_instruction, next_instruction, total_instructions,input_instruction):
    total_instructions += (instruction_codes.index(next_instruction) - instruction_codes.index(current_instruction)) % len(instruction_codes)
    print(f"Moving from {current_instruction} to {next_instruction}, total instructions now: {total_instructions}")
    input_instruction.remove(next_instruction)
    return total_instructions,list(input_instruction)

while len(input_instruction) > 0:        
    input_instruction = rearrange_input_instruction(input_instruction, current_instruction)
    print("\n\n",input_instruction)

    total_instructions, input_instruction = count_current_instruction(input_instruction, current_instruction, total_instructions)
    print("\nInput instruction after removing current instruction:", input_instruction)
    print("Total instructions so far:", total_instructions)

    if len(input_instruction) > 0:
        next_instruction = find_next_instruction(current_instruction,input_instruction)
        print(f"Selected next instruction: {next_instruction}")
        if next_instruction is None:
            break
        total_instructions, input_instruction = count_current_to_next_instruction(current_instruction, next_instruction, total_instructions,input_instruction)
        current_instruction = next_instruction
    else:
        break

print("Final total instructions:", total_instructions)
