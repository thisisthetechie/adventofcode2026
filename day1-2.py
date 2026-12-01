## Advent of Code 2026
from utils import *
from collections import Counter

aoc = AOC(__file__, False)

ids = []
top = 3
tmp = 1
for line in aoc.input:
  ids.append(line.rstrip('\n'))
ids = dict(Counter(ids).most_common()[:-top-1:-1])

for i in ids.keys():
  tmp = tmp * int(i)
print(f"IDs: {tmp}")

