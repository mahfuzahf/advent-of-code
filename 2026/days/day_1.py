# imports


# Constants
INPUT = '2026/resources/day-1/day_1_input.txt'
TEST = '2026/resources/day-1/day_1_test.txt'

#############################################################################################################

# get our input
def get_input(filename):

    # get our numbers
    ids = []

    # read the file
    with open (filename, 'r') as f:
        for line in f:
            ids.append(int(line))

    return ids


#############################################################################################################

## PUZZLE 1

# input
ids = get_input(INPUT)
num_ids = 3

# have a dictionary for ids and counts
count_dict = {}

for item in ids:
    # if item is in dict, add to count
    try:
        x = count_dict[item]
        count_dict[item] = x + 1

    # else add to dict
    except:
        count_dict[item] = 1

# sort the dictionary by counts
sorted_count = dict(sorted(count_dict.items(), key=lambda kv: kv[1], reverse=True))

# get the three most common
n_items = list(sorted_count.keys())[:3]
answer_1 = 1

# multiply together
for item in n_items:
    answer_1 *= item

print(answer_1)

#############################################################################################################

# PUZZLE 2
n_items = list(sorted_count.keys())[-3:]
answer_2 = 1

# multiply together
for item in n_items:
    answer_2 *= item

print(answer_2)

