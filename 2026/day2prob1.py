file = open('input.txt').read()

input_instruction = list(file)
input_instruction_counter = 0

instruction_codes = ['r', 'o', 'y', 'g', 'b', 'v']
current_instruction_counter = 0
total_instructions = 0


current_instruction = instruction_codes[current_instruction_counter]

def move_to_next_color(current_instruction_counter, instruction_codes, total_instructions):
    current_instruction_counter = (current_instruction_counter+1) %len(instruction_codes)
    total_instructions += 1
    return current_instruction_counter , total_instructions

while input_instruction_counter < len(input_instruction):

    current_instruction_counter, total_instructions = move_to_next_color(current_instruction_counter, instruction_codes, total_instructions)
    
    print("\n\ninput_instruction : " , input_instruction[input_instruction_counter])
    print("current_instruction : " , instruction_codes[current_instruction_counter])

    while instruction_codes[current_instruction_counter] != input_instruction[input_instruction_counter]:

        current_instruction_counter, total_instructions = move_to_next_color(current_instruction_counter, instruction_codes, total_instructions)



    print("\ncurrent_instruction_counter : " , current_instruction_counter)
    print("total_instructions : " , total_instructions)


    input_instruction_counter += 1

