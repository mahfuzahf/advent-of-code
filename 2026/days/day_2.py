# imports


# Constants
INPUT = '2026/resources/day-2/day_2_input.txt'
TEST = '2026/resources/day-2/day_2_test.txt'

#############################################################################################################

# get our input
def get_input(filename):
    # get our program
    program = []

    # read the file
    with open (filename, 'r') as f:
        while True:
            char = f.read(1)
            if not char:
                break
            program.append(char)

    return program


# sort program with custom alphabet
def rearrange_program(program):
    # custom alphabet
    alphabet = "rvbgyo"
    # sort by custom alphabet
    rearranged = sorted(program, key=lambda word: [alphabet.index(c) for c in word])
    return rearranged

#############################################################################################################

# PUZZLE 2
program = get_input(INPUT)
program = rearrange_program(program)    # comment out for PUZZLE 1

# create dictionary of waypoits
waypoints = {'r':1, 'o':2, 'y':3, 'g':4, 'b':5, 'v':6}
num_waypoints = len(waypoints)

current_state = 1
distance = 0

# begin looping in program
for instruction in program:
    # get how far to move
    dist = waypoints[instruction] - current_state
    # when we're at the violet waypoint, distance is just what waypoint value is
    if current_state == num_waypoints:
        dist = abs(waypoints[instruction])

    # do we move or loop back to colour
    if dist > 0:
        distance += dist
        current_state = waypoints[instruction]
    # if distance is 0, we have looped back to same waypoint
    elif dist == 0:
        distance += num_waypoints
    # we've gone backwards
    else:
        distance += (dist + num_waypoints)
        current_state = waypoints[instruction]

# print(program)
print(distance)



