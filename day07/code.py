import os.path
import re
from enum import Enum, auto
from collections import defaultdict
from sympy import symbols, Eq, solve

def read_input(input_file_name):
    input_file = os.path.join(os.path.dirname(__file__), input_file_name)
    with open(input_file, "r") as f:
        lines = f.readlines()
        return lines

# --- Day 7: Lava Flows ---
# The Elves bring the train to a stop at the base of a large volcano. An 
# entire barrel of quantum uncertainty has been buried here under the ash and 
# volcanic rock for security reasons.

# For additional security reasons (and definitely not just because the Elf 
# responsible for bringing the shovel forgot to bring the shovel), the Elves 
# didn't bring the shovel.

# Fortunately, there is an emergency backup shovel nearby, which can be found 
# by following the very convenient emergency backup shovel location 
# instructions (your puzzle input) that one of the Elves keeps taped to the 
# inside of his hat at all times.

# The location instructions describe a set of 2D locations, each named by a 
# unique sequence of capital letters. The locations are described in the 
# following ways:

# - X is at 123,456 means that location X is at coordinates 123,456.
# - Y is -2,+8 from X means that location Y's coordinates can be found by 
#   starting at location X and then going -2,+8 from there. (So, if X were 
#   at 123,456, then Y would be at 121,464.)
# - Z is between X and Y means that location Z is exactly halfway between 
#   locations X and Y. (So, if X were at 123,456 and Y were at 121,464, 
#   then Z would be at 122,460.)

# For example:
# A is at 10606,13707
# B is +17,-161 from A
# C is -91,+60 from D
# E is at 10379,13888
# G is +0,-0 from H
# SHOVEL is between F and C
# F is at 9960,13817
# D is between E and B

# You can find the SHOVEL by following the instructions as necessary:
# - SHOVEL is between F and C. F is at 9960,13817, but C is unknown.
# - C is -91,+60 from D, but the location of D is unknown.
# - D is between E (at 10379,13888) and B (unknown).
# - B is +17,-161 from A (which is at 10606,13707). So, B must be at 
#   10623,13546.
# - Now that B and E are known, D must be exactly halfway between them at 
#   10501,13717.
# - That means C must be at 10410,13777 (-91,+60 from D).
# - Since SHOVEL is exactly halfway between F (9960,13817) and C, SHOVEL 
#   must be at 10185,13797.

# So, in this example, the SHOVEL is at 10185,13797.

# As he hands you the document from the inside of his hat, the Elf warns you 
# to be careful; there are a lot of extra unrelated instructions in there for 
# non-shovel things. What are the coordinates of the SHOVEL?

class InstructionType(Enum):
    ABSOLUTE = auto()
    RELATIVE = auto()
    BETWEEN = auto()

class Instruction:

    def __init__(self, str_repr):
        self.name = str_repr.split()[0]
        self.x = None
        self.y = None

        if "is at" in str_repr:
            self.type = InstructionType.ABSOLUTE
            self.x, self.y = map(int, re.findall(r"-?\d+", str_repr))

        elif "from" in str_repr:
            self.type = InstructionType.RELATIVE
            self.rel_x, self.rel_y = map(int, re.findall(r"[+-]?\d+", str_repr))
            self.ref1 = str_repr.split()[-1]

        elif "between" in str_repr:
            self.type = InstructionType.BETWEEN
            self.ref1, self.ref2 = re.findall(r"between (\w+) and (\w+)", str_repr)[0]

    def get_name(self):
        return self.name

    def position_known(self):
        return self.x is not None and self.y is not None
    
    def get_position(self):
        return self.x, self.y

    def set_relative_position(self, x1, y1):
        self.x = x1 + self.rel_x
        self.y = y1 + self.rel_y

    def set_between_position(self, x1, y1, x2, y2):
        self.x = (x1 + x2) // 2
        self.y = (y1 + y2) // 2

def resolve(name, instructions):
    instruction = instructions[name]
    if instruction.position_known():
        return instruction.get_position()
    if instruction.type == InstructionType.RELATIVE:
        instruction.set_relative_position(*resolve(instruction.ref1, instructions))
    elif instruction.type == InstructionType.BETWEEN:
        instruction.set_between_position(*resolve(instruction.ref1, instructions), *resolve(instruction.ref2, instructions))
    return instruction.get_position()

def compute_part_1(input_file_name="input.txt"):
    input = read_input(input_file_name)
    instructions = {instruction.get_name(): instruction for line in input for instruction in [Instruction(line)]}
    position = resolve("SHOVEL", instructions)
    return f"{position[0]},{position[1]}"

# 17946,15472
# That's the right answer! You are one gold star closer to collecting the 
# present supplies.

# --- Part Two ---
# The Elves excitedly locate the shovel under a pile of excellent 
# metamorphic rocks! Unfortunately, there's another problem.

# As an even further layer of security, the Elves also don't actually know 
# where the barrel of quantum uncertainty was buried.

# Fortunately, the Elf who gave you the instructions remembers one important 
# detail: they buried it under a giant X.

# Check your location instructions again. What are the coordinates of the X?

def compute_part_2(input_file_name="input.txt"):
    input = read_input(input_file_name)
    # Need to resolve circular dependencies in instructions
    instructions = defaultdict(list)
    for line in input:
        instruction = Instruction(line)
        instructions[instruction.name].append(instruction)
    names = set(instructions)
    for variants in instructions.values():
        for instruction in variants:
            if instruction.type == InstructionType.RELATIVE:
                names.add(instruction.ref1)
            elif instruction.type == InstructionType.BETWEEN:
                names.update([instruction.ref1, instruction.ref2])
    x = {name: symbols(f"x_{name}") for name in names}
    y = {name: symbols(f"y_{name}") for name in names}
    equations = []
    for name, variants in instructions.items():
        for instruction in variants:
            if instruction.type == InstructionType.ABSOLUTE:
                equations += [
                    Eq(x[name], instruction.x),
                    Eq(y[name], instruction.y)
                ]
            elif instruction.type == InstructionType.RELATIVE:
                equations += [
                    Eq(x[name], x[instruction.ref1] + instruction.rel_x),
                    Eq(y[name], y[instruction.ref1] + instruction.rel_y)
                ]
            elif instruction.type == InstructionType.BETWEEN:
                equations += [
                    Eq(2 * x[name], x[instruction.ref1] + x[instruction.ref2]),
                    Eq(2 * y[name], y[instruction.ref1] + y[instruction.ref2])
                ]
    solution = solve(equations, list(x.values()) + list(y.values()), dict=True) # really slow -.-
    if not solution:
        raise ValueError("No solution found")
    result = solution[0]
    return f"{result[x['X']]},{result[y['X']]}"

# 10489,10328
# That's the right answer! You are one gold star closer to collecting the 
# present supplies.

if __name__ == "__main__":
    print(f"PART 1: {compute_part_1()}")
    print(f"PART 2: {compute_part_2()}")