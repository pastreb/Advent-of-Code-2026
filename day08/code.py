import os.path
import re

def read_input(input_file_name):
    input_file = os.path.join(os.path.dirname(__file__), input_file_name)
    with open(input_file, "r") as f:
        lines = f.readlines()
        return lines


class Dummy:
    def __init__(self):
        self.dummy = 0

    def setup(self, input):
        for set in re.findall(r"[^;]+", input):
            pass

# --- Day 8: Word Pass ---
# This mountain pass is the only entrance to a large underground neutrino 
# collector, and so the Elves made sure to put a dedicated train station here 
# for easy neutrino transportation.

# To access the facility, you need to know a special word which acts as the 
# password for the pass. The pass password word used to be too easy to guess, 
# so now the Elves instead generate it anticryptographically from a seed and 
# some parameters (your puzzle input). Once generated, you can pass the pass 
# password word challenge by passing the pass password word to the pass 
# facility warden.

# The seed is a small string of letters that act as the starting point for 
# the string extension algorithm. The algorithm lets you generate a much 
# longer string of letters from the seed. The parameters tell you which 
# letters in the much longer string are the actual password.

# The algorithm extends the seed into a much longer string over a series of 
# steps. Each step takes the string from the previous step as input and 
# produces a new, longer string. (On step 1, there is no previous step, and 
# so its input is the seed.)

# On each step N (starting with N=1), find the N letters that start from the 
# Nth letter in the string, and copy those letters in the reverse order to 
# the end of the string. So, step 1 would use just the first letter of the 
# string, step 2 would use the 2 letters starting with the 2nd letter in the 
# string, step 3 would use the 3 letters starting with the 3rd letter in the 
# string, and so on.

# For example, suppose you had the following situation:

# Seed: abcde
# Password start: 60
# Password length: 8

# First, use the algorithm to extend the seed until it is long enough to 
# contain the password. In this diagram, ^ points at the letters that are 
# about to be copied, and v points at where those letters ended up (in 
# reverse order) after that step completed:

# Step 1:
# abcde
# ^    v
# abcdea

# Step 2:
# abcdea
#  ^^   vv
# abcdeacb

# Step 3:
# abcdeacb
#   ^^^   vvv
# abcdeacbedc

# Step 4:
# abcdeacbedc
#    ^^^^    vvvv
# abcdeacbedccaed

# Step 5:
# abcdeacbedccaed
#     ^^^^^      vvvvv
# abcdeacbedccaedebcae

# Step 6:
# abcdeacbedccaedebcae
#      ^^^^^^         vvvvvv
# abcdeacbedccaedebcaecdebca

# Step 7:
# abcdeacbedccaedebcaecdebca
#       ^^^^^^^             vvvvvvv
# abcdeacbedccaedebcaecdebcaaccdebc

# Step 8:
# abcdeacbedccaedebcaecdebcaaccdebc
#        ^^^^^^^^                  vvvvvvvv
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdeb

# Step 9:
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdeb
#         ^^^^^^^^^                        vvvvvvvvv
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccde

# Step 10:
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccde
#          ^^^^^^^^^^                               vvvvvvvvvv
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd

# Step 11:
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd
#           ^^^^^^^^^^^                                       vvvvvvvvvvv
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc

# Once the string is long enough to contain the password, it can be read from 
# the string based on the "Password start" and "Password length" parameters:

# Password starting at 60th letter, 8 letters long:
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc
#                                                            ^^^^^^^^

# So, in this example, the password is dceacbed.

# Using the seed, password start, and password length given to you by the 
# Elves, what is the password?

def compute_part_1(input_file_name="input.txt"):
    input = read_input(input_file_name)
    seed = input[0].replace("\n", "").split(" ")[-1]
    pw_start = [int(x) for x in re.findall(r"\d+", input[1])][0]
    pw_len = [int(x) for x in re.findall(r"\d+", input[2])][0]
    pos = 0
    while len(seed) < pw_start + pw_len - 1:
        seed = seed + seed[pos:pos+pos+1][::-1]
        pos += 1
    return seed[pw_start-1:pw_start+pw_len-1]

# vvbgdvckbqrdkvcq
# That's the right answer! You are one gold star closer to collecting the 
# present supplies.

# --- Part Two ---
# The pass facility warden says the pass password word does not pass. The 
# Elves look worried for a moment, but then realize they forgot to tell you 
# about a recent change to the security protocol:

# You need to add 100000000000000 to the "Password start" value.

# So, using the same example as before:

# Seed: abcde
# Password start: 60
# Password length: 8

# The actual password start value you would need to use in this example is 
# 100000000000060. After running the string extension algorithm a bit longer, 
# you can find the correct password in the extended string by looking at the 
# 8 letters starting with the 100000000000060th letter: edebcaac.

# Add 100000000000000 to your password start. What is the new password?

# => After step n, the string has length len(seed) + n*(n+1)/2
def find_step_before(pos, seed):
    n = 0
    while len(seed) + n*(n+1)/2 <= pos:
        # Takes quite a while, could probably be replaced by a formula
        n += 1
    return n-1

def backtrace_char(pos, seed):
    while pos >= len(seed):
        n = find_step_before(pos, seed)
        previous_length = len(seed) + n*(n+1)//2
        offset = pos - previous_length
        # The character was appended in step n+1.
        # That step copies n+1 characters starting at index n (0-based).
        # Example: n = 3 (step 4)
        # Original: a b c d e a c b e d c
        #                 ^ ^ ^ ^
        # Index:          3 4 5 6
        # Reversed:       c a e d
        # The substring starts at index n and ends at index 2*n.
        # Since it is reversed, we count backwards from 2*n.
        pos = 2*n-offset
    return seed[pos]

def compute_part_2(input_file_name="input.txt"):
    input = read_input(input_file_name)
    seed = input[0].replace("\n", "").split(" ")[-1]
    pw_start = [int(x) for x in re.findall(r"\d+", input[1])][0]+100000000000000
    pw_len = [int(x) for x in re.findall(r"\d+", input[2])][0]
    return "".join(backtrace_char(pos, seed) for pos in range(pw_start - 1, pw_start - 1 + pw_len))

# cqrkdgbvdgbvcqqb
# That's the right answer! You are one gold star closer to collecting the 
# present supplies.

if __name__ == "__main__":
    print(f"PART 1: {compute_part_1()}")
    print(f"PART 2: {compute_part_2()}")
