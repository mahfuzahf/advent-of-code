# imports
import utils as ut

# Constants
INPUT = '2026/resources/day-3/day_3_input.txt'
TEST = '2026/resources/day-3/day_3_test.txt'

#############################################################################################################

# get our input
# make it a grid - call ut.file_to_grid()

#############################################################################################################

# PUZZLE 1

# read file as grid
grid = ut.file_to_grid(INPUT)
# get how long grid is 
length = len(grid)
# count squares
squares = 0

# for each row in the grid
for i in range(length):
    # iterate until find a #
    for j in range(length):
        if grid[i][j] == '#':
            # find when we next hit another #
            k = j + 1
            side_len = 1
            while (k < length) & ((i + side_len) < length):
                if grid[i][k] != '#':
                    side_len += 1
                    k += 1
                # else we've found a side
                else:
                    # now check if the other two corner's are there 
                    if (grid[i+side_len][j] == '#') & (grid[i+side_len][k] == '#'):
                        # if they're both # then its a square
                        squares += 1
                        side_len += 1
                        k += 1
                    # else it isnt and continue?
                    else:
                        side_len += 1
                        k += 1

print("Part 1:", squares)


#############################################################################################################

# PUZZLE 2 - also works for part 1 inputs

# do the same as before, but instead of iterating along the row, iterate down and right
# so e.g check down 1 & right one 
# need to make sure however many we go down we have that many back 

# count squares
squares = 0

# for each row in the grid
for i in range(length):
    # iterate until find a #
    for j in range(length):
        if grid[i][j] == '#':
            # look at next one and iterate across the rest of the row
            k = j + 1
            # how much we're going along
            along = 1
            # how much we're going down - start with going along like normal
            down = 0

            # while we can still search downwards - manhattan distance
            while ((i + along + down) < length):

                # while we haven't reached the edge of the row, and we have enough behid that matches how much 
                # we've gone down
                while (k < length) & ((j-down) >= 0) & ((i + along + down) < length):
                    # if we haven't found a tree, keep moving along
                    if grid[i+down][k] != '#':
                        along += 1
                        k += 1

                    # else we've found a side
                    else:
                        # check if corners are there
                        if (grid[i+along][j-down] == '#') & (grid[i+along+down][k-down] == '#'):
                            # if they're both # then its a square
                            squares += 1
                            along += 1
                            k += 1
                        # else it isnt and continue?
                        else:
                            along += 1
                            k += 1

                # increase down and reset along and k
                down += 1
                # reset along
                along = 1
                k = j + 1

print("Part 2:", squares)



