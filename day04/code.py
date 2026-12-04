import os.path
import re

def read_input(input_file_name):
    input_file = os.path.join(os.path.dirname(__file__), input_file_name)
    with open(input_file, "r") as f:
        lines = f.readlines()
        return lines

# --- Day 4: Perilous Pier ---

# The ever-growing train slowly rolls to a stop near an array of shipping 
# containers at the top secret North Pole port. Although these containers 
# surely hold many useful things, the Elves are specifically looking for a 
# shipment of parabolas.

# The shipping containers are normally well-organized, but things have fallen 
# into mild disarray due to the recent weather. Even the barcodes on the 
# shipping containers have been too damaged to read clearly!

# You'll need to repair the shipping container barcodes before you can track 
# down the parabolas. You go to make a list of all of the existing barcodes, 
# but one of the Elves seems to have anticipated this situation and has 
# already put together the list (your puzzle input) for you.

# Each line of text in the list represents a single barcode. Barcodes consist 
# of an ordered list of any of six colors: red (r), orange (o), yellow (y), 
# green (g), blue (b), and violet (v).

# However, none of the barcodes are in good condition, and parts of the 
# barcodes can't be read at all; whenever a color can't be determined, a 
# question mark (?) is given instead.

# For example:

# rgbrgbrgbr
# ?rv
# o??v???y
# ??bg?v??
# ??b?????
# ???

# Because of the damage, all of the barcodes need to be reprinted. There is a 
# barcode printer available, but it costs money to use due to a licensing 
# agreement nobody can quite remember.

# Strangely, the barcode printer charges money per instruction and not based 
# on the length of the barcode being printed. Each instruction consists of a 
# single color, and once you push "print", it will repeat that list of 
# instructions until it has produced a barcode of the desired length. (Once a 
# barcode is printed, the printer's memory is cleared automatically, so you 
# can't reuse instructions between barcodes.)

# So, to produce the barcode rgbrgbrgbr, you could provide the printer with 
# the instructions rgbrgbrgbr, but that would be more expensive than 
# necessary. Instead, you'll need to give it the shortest sequence of 
# instructions possible. If you provide the printer with merely rgb, then it 
# will repeat that sequence until the correct length is reached, producing 
# exactly the desired output of rgbrgbrgbr (the final gb or any future rgbs 
# are cut off automatically). So, the fewest instructions you could give the 
# barcode printer to produce rgbrgbrgbr is 3.

# The next barcode, ?rv, contains an illegible color. These colors probably 
# weren't important anyway, so you can have the barcode printer produce any 
# color you like in those positions. So, while instructions like orv would 
# cause the barcode to produce output matching the two known colors in the 
# correct positions, you can be more efficient; the instructions vr would 
# cost only 2 and produce the barcode vrv (cutting off the next rvrvrvr...), 
# matching all of the known colors in the barcode you're trying to replace.

# The barcode o??v???y requires a minimum of five instructions to reproduce, 
# such as ovyvo. These instructions would cause the barcode printer to 
# produce ovyvoovy.

# The barcode ??bg?v?? requires a minimum of four instructions; one way to do 
# this is with bvbg, producing bvbgbvbg.

# The barcode ??b????? requires a minimum of one instruction, b, which 
# produces bbbbbbbb.

# The fully-illegible barcode ??? can be replaced by sending the printer any 
# instructions, so the minimum number of required instructions is one (like, 
# for example, r, which would produce rrr).

# So, in this example, the total number of instructions required to produce 
# every barcode is 16 (3 + 2 + 5 + 4 + 1 + 1).

# Figure out the fewest number of instructions required to reprint each 
# barcode in the list. What is the total number of required instructions?

def check_instruction(instr, barcode):
    for i in range(len(barcode)):
        if barcode[i] == "?":
            continue
        if instr[i%len(instr)] != barcode[i]:
            return False
    return True

def shortest_instruction_length(instr, barcode):
    if len(instr) > 0 and check_instruction(instr, barcode):
        return len(instr)
    if barcode[len(instr)] != "?":
        return shortest_instruction_length(instr + barcode[len(instr)], barcode)
    else:
        return min([shortest_instruction_length(instr + color, barcode) for color in ["r", "o", "y", "g", "b", "v"]])

def compute_part_1(input_file_name="input.txt"):
    input = read_input(input_file_name)
    n_instructions = 0
    for barcode in input:
        barcode = barcode.strip('\n')
        n_instructions += optimized_shortest_instruction_length(barcode)
    return n_instructions

# 7823
# That's the right answer! You are one gold star closer to collecting the 
# present supplies.

# --- Part Two ---
# You give the Elves the barcode printer instructions, but there seems to 
# have been a miscommunication. That document they gave you wasn't a list of 
# barcodes - it was one barcode. They aren't sure how all the random 
# newlines got in there.

# Start by removing all of the newlines in your document; this will leave you 
# with the actual, very long barcode that needs reprinting. For example, 
# suppose you were originally given this document:

# rro??
# ?g
# ?g???
# ??r?????
# ??g?
# ??
# yy?v?o
# ???v
# b?g??
# ?y??v?or
# ????r?o
# ??
# ?????
# ?r??v?r

# Removing the extra whitespace leaves you with this long barcode:

# rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r

# You still need to find the shortest sequence of instructions which causes 
# the printer to eventually produce the barcode. In this example, this 
# requires a minimum of 16 instructions, such as rrovbrgogryybvro.

# What is the fewest number of instructions required to reprint the single 
# giant barcode?

def optimized_shortest_instruction_length(barcode):
    for length in range(1, len(barcode)+1): # check all possible lengths
        instr = ["?"] * length
        success = True
        for i in range(len(barcode)):
            if barcode[i] == "?":
                continue # anything works
            if instr[i%length] == "?":
                instr[i%length] = barcode[i] # color needs be set
            elif instr[i%length] != barcode[i]:
                success = False
                break
        if success:
            return length

def compute_part_2(input_file_name="input.txt"):
    barcode = "".join([line.strip('\n') for line in read_input(input_file_name)])
    return optimized_shortest_instruction_length(barcode)

# 1803
# That's the right answer! You are one gold star closer to collecting the 
# present supplies.

if __name__ == "__main__":
    print(f"PART 1: {compute_part_1()}")
    print(f"PART 2: {compute_part_2()}")