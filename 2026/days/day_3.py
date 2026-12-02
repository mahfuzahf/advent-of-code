# imports


# Constants
INPUT = '2026/resources/day-3/day_3_input.txt'
TEST = '2026/resources/day-3/day_3_test.txt'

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

#############################################################################################################

# PUZZLE 1

#############################################################################################################

# PUZZLE 2
