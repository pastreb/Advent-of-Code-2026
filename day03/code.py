import os.path
import re

def read_input(input_file_name):
    input_file = os.path.join(os.path.dirname(__file__), input_file_name)
    with open(input_file, "r") as f:
        lines = f.readlines()
        return lines

# --- Day 3: Foggy Forest ---
# The train comes to a stop in a large, misty forest. The Elves are here for 
# petrichor, and they need the highest quality petrichor possible. The best 
# petrichor comes from natural forests, but the Elves are having trouble 
# remembering whether this part of the forest is natural or artificial.

# The local afforestation protocols call for trees in artificial forests to 
# be somewhat evenly spaced, causing them to sometimes appear in predictable 
# arrangements. Even if the forest has been left unattended for a while, 
# these predictable arrangements can sometimes still be detected.

# That's where you come in. The Elves hand you a map of all of the trees in 
# the area (your puzzle input).

# The map is a grid where each position either contains a tree (#) or just 
# ground (.). Your job is to count the number of times that four trees occur 
# exactly at the four corners of a grid-aligned square.

# For example, each of these small maps contains one square:

# #...#
# .....
# .....
# .....
# #...#

# .#..#
# .....
# .....
# .#..#
# .....

# .....
# .....
# .##..
# .##..
# .....

# #.###
# .##.#
# ##.##
# .#.#.
# .##.#

# These maps each contain two squares:

# #..#
# .##.
# .##.
# #..#

# #...#
# .....
# ..#.#
# .....
# #.#.#

# #...#..
# .......
# ..#...#
# .......
# #...#..
# .......
# ..#...#

# .##..
# .##.#
# .....
# #.##.
# ..##.

# This map contains 5 squares (four small and one large):

# #.#.#
# .....
# #.#.#
# .....
# #.#.#

# This map contains 30 squares:

# #####
# #####
# #####
# #####
# #####

# Analyze your map of all the trees in the area. How many squares does the 
# map contain?

def count_squares(i, j, map):
    n_squares = 0
    for k in range(1, min(len(map)-i, len(map)-j)):
            if map[i+k][j] == "#" and map[i][j+k] == "#" and map[i+k][j+k] == "#":
                n_squares += 1
    return n_squares

def compute_part_1(input_file_name="input.txt"):
    input = read_input(input_file_name)
    map = [list(line.strip('\n')) for line in input]
    n_squares = 0
    for i in range(len(map)):
        for j in range(len(map[i])):
            if map[i][j] == "#":
                n_squares += count_squares(i, j, map)
    return n_squares

# 343
# That's the right answer! You are one gold star closer to collecting the 
# present supplies.

# --- Part Two ---
# As you're finishing your analysis, one of the Elves points out that the 
# local afforestation protocols don't actually require that the trees be 
# planted in a grid-aligned way. The resulting squares might be rotated!

# Your job is once again to count squares, but now, you'll need to include 
# squares at any rotation. For example, these maps each contain one square:

# #...#
# .....
# .....
# .....
# #...#

# .#...
# ....#
# .....
# #....
# ...#.

# ..#..
# .....
# #...#
# .....
# ..#..

# ....#..
# .......
# #......
# .......
# ......#
# .......
# ..#....

# These maps each contain 6 squares (four small squares, 
# a medium square, and a large square):

# #..#..#
# .......
# .......
# #..#..#
# .......
# .......
# #..#..#

# ..#....
# ....#..
# .#....#
# ...#...
# #....#.
# ..#....
# ....#..

# This map contains 5 squares:

# #.###
# .##.#
# ##.##
# .#.#.
# .##.#

# This map contains 196 squares:

# #######
# #######
# #######
# #######
# #######
# #######
# #######

# Analyze your map again. Allowing for rotated squares, how many squares does 
# the map contain?

def list_rotated_squares(i, j, map):
    squares = set()
    for k in range(1, min(len(map)-i, len(map)-j)):
        for s in range(0, k):
            if j+s >= len(map) or i+s >= len(map):
                continue
            if map[i][j+s] == "#" and map[i+k-s][j] == "#" and map[i+s][j+k] == "#" and map[i+k][j+k-s] == "#":
                squares.add(((i, j+s), (i+k-s, j), (i+s, j+k), (i+k, j+k-s)))
    return squares

def compute_part_2(input_file_name="input.txt"):
    input = read_input(input_file_name)
    map = [list(line.strip('\n')) for line in input]
    squares = set()
    for i in range(len(map)):
        for j in range(len(map[i])):
            squares.update(list_rotated_squares(i, j, map))
    return len(squares)

# 1413
# That's the right answer! You are one gold star closer to collecting the 
# present supplies.

if __name__ == "__main__":
    print(f"PART 1: {compute_part_1()}")
    print(f"PART 2: {compute_part_2()}")