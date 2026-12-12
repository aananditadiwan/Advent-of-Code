file = open('input.txt').read()

input_instruction = list(file)
input_instruction_counter = 0

instruction_codes = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}

total_instructions = 0
current_instruction = 'r'



while input_instruction_counter < len(input_instruction):


    print("\n\ninput_instruction : " , input_instruction[input_instruction_counter])
    print("instruction needed = " , instruction_codes[input_instruction[input_instruction_counter]])

    steps_needed = (instruction_codes[input_instruction[input_instruction_counter]] - instruction_codes[current_instruction]) %len(instruction_codes)

    if steps_needed == 0:   # same color: travel a full cycle to the next one
        steps_needed = 6
    print("steps_needed : " , steps_needed)

    total_instructions += steps_needed
    print("total_instructions : " , total_instructions)

    current_instruction = input_instruction[input_instruction_counter]


    input_instruction_counter += 1


