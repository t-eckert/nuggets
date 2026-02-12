import random
import sys

gifters = []
exclusive_groups = []
pairs = []

with open(sys.argv[1], "r") as f:
    for line in f:
        gifters.append(line.strip())

with open(sys.argv[2], "r") as f:
    for line in f:
        group = [person.strip() for person in line.split(",")]
        exclusive_groups.append(group)

if len(gifters) % 2 != 0:
    print("Number of gifters must be even")
    sys.exit(1)

def pair():
    random.shuffle(gifters)

    pairs = []
    for i in range(len(gifters)//2):
        pairs.append((gifters[i], gifters[-i-1]))

    return pairs

def is_valid(pairs):
    for pair in pairs:
        for group in exclusive_groups:
            if pair[0] in group and pair[1] in group:
                return False

    return True

paired = False
while not paired:
    pairs = pair()
    paired = is_valid(pairs)

print("Pairs:")
for pair in pairs:
    print(pair)
