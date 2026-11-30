def first_pass(file_path):
    symbols = {}
    instructions = []
    rom_address = 0

    with open(file_path, "r") as file:
        for line_number, raw_line in enumerate(file, start=1):
           line = "".join(raw_line.split("//")[0].split())
           if not line:
                continue
           if line.startswith("(") and line.endswith(")"):
                label = line[1:-1].strip()
                if label in symbols:
                    print(
                        f"Warning: Duplicate label '{label}' "
                        f"at line {line_number}"
                    )
                else:
                    symbols[label] = rom_address
           else:
                instructions.append((line_number, line))
                rom_address += 1

    return symbols, instructions

PREDEFINED_SYMBOLS = {
    "SP": 0,
    "LCL": 1,
    "ARG": 2,
    "THIS": 3,
    "THAT": 4,
    "SCREEN": 16384,
    "KBD": 24576
}

for i in range(16):
    PREDEFINED_SYMBOLS[f"R{i}"] = i


def convert_a_instruction(instruction, symbols, next_variable_address):
    value = instruction[1:]

    if value.isdigit():
        address = int(value)

    elif value in symbols:
        address = symbols[value]

    else:
        address = next_variable_address
        symbols[value] = address
        next_variable_address += 1

    binary = format(address, "016b")

    return binary, next_variable_address


# Computation (comp) binary codes
COMP = {
    "0":   "0101010",
    "1":   "0111111",
    "-1":  "0111010",
    "D":   "0001100",
    "A":   "0110000",
    "!D":  "0001101",
    "!A":  "0110001",
    "-D":  "0001111",
    "-A":  "0110011",
    "D+1": "0011111",
    "A+1": "0110111",
    "D-1": "0001110",
    "A-1": "0110010",
    "D+A": "0000010",
    "D-A": "0010011",
    "A-D": "0000111",
    "D&A": "0000000",
    "D|A": "0010101",

    "M":   "1110000",
    "!M":  "1110001",
    "-M":  "1110011",
    "M+1": "1110111",
    "M-1": "1110010",
    "D+M": "1000010",
    "D-M": "1010011",
    "M-D": "1000111",
    "D&M": "1000000",
    "D|M": "1010101"
}

# Destination binary codes
DEST = {
    "":    "000",
    "M":   "001",
    "D":   "010",
    "MD":  "011",
    "A":   "100",
    "AM":  "101",
    "AD":  "110",
    "AMD": "111"
}

# Jump binary codes
JUMP = {
    "":    "000",
    "JGT": "001",
    "JEQ": "010",
    "JGE": "011",
    "JLT": "100",
    "JNE": "101",
    "JLE": "110",
    "JMP": "111"
}


def convert_c_instruction(instruction):

    dest = ""
    jump = ""

    # Separate jump part
    if ";" in instruction:
        instruction, jump = instruction.split(";")

    # Separate destination part
    if "=" in instruction:
        dest, comp = instruction.split("=")
    else:
        comp = instruction

    # Remove unnecessary spaces
    dest = dest.strip()
    comp = comp.strip()
    jump = jump.strip()

    # Generate 16-bit instruction
    binary = "111" + COMP[comp] + DEST[dest] + JUMP[jump]

    return binary


def assemble_file(input_file, output_file):
    symbols, instructions = first_pass(input_file)
    symbols.update(PREDEFINED_SYMBOLS)
    next_variable_address = 16

    machine_code = []
    for line_number, instruction in instructions:

        if instruction.startswith("@"):
            binary, next_variable_address = convert_a_instruction(
                instruction,
                symbols,
                next_variable_address
            )
        else:
            binary = convert_c_instruction(instruction)
        machine_code.append(binary)
    with open(output_file, "w") as file:
        for binary in machine_code:
            file.write(binary + "\n")

    print("\nAssembly completed successfully!")
    print("Output file:", output_file)
    print("Total instructions:", len(machine_code))




if __name__ == "__main__":

    test_files = [
        "official_tests/Add.asm",
        "official_tests/Max.asm",
        "official_tests/Rect.asm",
        "official_tests/Pong.asm",
        "Box.asm"
    ]
    for input_file in test_files:
        output_file = input_file.replace(".asm", ".hack")
        print("\nProcessing:", input_file)
        assemble_file(input_file, output_file)
