# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 14:17:12 2026

@author: orsin005

Advent of code day 2



Part 1:
https://adventofcode.com/2026/day/2#part1
The waypoints appear in a repeating pattern of six colors: 
red (r), orange (o), yellow (y), green (g), blue (b), and violet (v). 
The robot starts at a red waypoint. So, the first few waypoints look like this:
roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...

The robot has a program (your puzzle input) which tells it which color of waypoint to go to next. 
The robot always goes to the very next waypoint of the indicated color. 
So, if the robot were at a red waypoint, an instruction of o would cause it to 
travel a distance of 1 (to the waypoint directly in front of it), 
while an instruction of r would cause it to travel a distance of 6 
before it found the next red waypoint.

Part 2:
https://adventofcode.com/2026/day/2#part2

rearrange the instruction to maximize travel distance
"""

WAYPOINT_MAP = {
    'r' : 1,
    'o' : 2,
    'y' : 3,
    'g' : 4,
    'b' : 5,
    'v' : 6
    }
WAYPOINT_ORDER = list('roygbv')

PUZZLE_INPUT: str = "goobbvvbgrgbgvgbgbgrvvvbborbooorvgobgvvvrrbvrbgoogvrggoggboogvroggvbvvgbgrbgvoovgvvrbogvbbobgovbbgbvbgovgbobbgbvgobgbgggbbbgvggbrrvboggggrrrrbvvrrgbbovgvobogboggggbogvvoovbrvbbgvoovobogovbrbrbovggrgrrvgvvbgrvrvrgrrvbrogvbrggoovobrgbvbbgbbvogbbrvvbgbbbgvggbogvobgovgorogovvgorvgbrogbrbbvoobgrovboogovbbgoggrogovgbgrbgvbgrbgovbbvvovbborboogbrvorgoogvogbbvogbvvbbbbggggbbobgvrvoorbrgvgbgbbvogrbogbovrvobvvvvbbgbvbbvogobgrobvvbgbbrbbvvbggogbbbbrrrbbvgrgbgvrbrbrorvogggogvbboggrbrovbgrbrroobooogbvgvggbovgogbggrvovrggrgogbgbovbbgbogvgbrbbvvorgboobgbvorrbvvgbobbggbgovgboogorbobogorbobovgobgbovvbobbbbvvoovvgoogbbroggvgbobbogggvgvggogrgboobvgggborvbbgvgbgoobbgborvbgvogvoobovovogbvovvoobbvvbbvvobgooobvgggovgogggvvgbbvgrrobrboovrbggobooovrogbbrvbbrbvrovgvvrggogrbbbbrbrobvovovvrovvgrgggvrogovbgggovboobgvbgvbvrvovrbgbobbvrgbvggvrvggvgvbbogoroogbvvbbgbborvgrgbbroboobobobbggvvobrggbvvorggbrbgrrgbbbrrbbgrbbvvgrvvrbbgrbrgbrbrbrbvgro"
# PUZZLE_INPUT: str = "gorgbv"
# PUZZLE_INPUT: str = "vrvbvg"

way_point_pos = lambda pos: WAYPOINT_ORDER.index(pos)

def traverse_distance(program_input: str) -> int:
    """
    Total distance traveled following the program, starting from a red waypoint.

    The leading 'r' added here is the robot's starting position, not an
    instruction. Callers should pass the raw program without it.

    Parameters
    ----------
    program_input : str
        Sequence of waypoint color instructions (r, o, y, g, b, v).

    Returns
    -------
    int
        Total distance traveled across all instructions.
    """
    program_input: str = 'r' + program_input
    cycle_len: int = len(WAYPOINT_ORDER)
    
    total_distance: int = 0
    for pos_i, pos_j in zip(program_input[:-1], program_input[1:]):
        waypoint_pos_i: int = way_point_pos(pos_i) #index of the waypoint at postiion i
        waypoint_pos_j: int = way_point_pos(pos_j) #index of the waypoint at position j
        total_distance += (waypoint_pos_j - waypoint_pos_i - 1) % cycle_len + 1
    
    return total_distance

def maximize_travel_distance(program_input: str) -> tuple[int, str]:
    """
    Part 2: rearrange the program to maximize total travel distance.

    Groups instructions by color so same-color hops are full laps, ordered
    r, v, b, g, y, o so each change between groups costs only 1 relative
    to a full lap.

    Parameters
    ----------
    program_input : str
        Sequence of waypoint color instructions (r, o, y, g, b, v),
        without the starting 'r'.

    Returns
    -------
    tuple[int, str]
        The maximal distance and the rearranged program that achieves it.
    """
    cycle_len: int = len(WAYPOINT_ORDER)
    
    sorted_input: str = ''.join(sorted(program_input, key=lambda x: -way_point_pos(x) % cycle_len))
    
    maximal_distance = traverse_distance(sorted_input)

    return maximal_distance, sorted_input
    
    

if __name__ == '__main__':
    # Part 1
    part_1_distance: int = traverse_distance(PUZZLE_INPUT)
    print(f"{part_1_distance=}")
    
    # Part 2
    part_2_distance, maximized_route = maximize_travel_distance(PUZZLE_INPUT)
    print(f"{part_2_distance=}")