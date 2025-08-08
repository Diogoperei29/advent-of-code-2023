import sys
import re
import collections
import math

f = open("input.txt").read().strip()
l = f.split('\n')

paths = {}

dir = l[0].strip()

for ln in l[2:]:
    paths[ln.split('=')[0].split(' ')[0]] = (ln.split(',')[0][7:10], ln.split(',')[1][1:4])

# Challenge 1
result = 0

curr_spot = 'AAA'

while(curr_spot != 'ZZZ'):
    for ch in dir:
        if ch == 'R':
            curr_spot = paths[curr_spot][1]
        if ch == 'L':
            curr_spot = paths[curr_spot][0]
        result += 1
        if curr_spot == 'ZZZ':
            break
            
print("CH1: " + str(result))
# 12083

# Challenge 2
result = 0

curr_spots = [key for key in paths if key[2] == 'A']
spots_Zs = []

for i, spot in enumerate(curr_spots):
    result = 0
    while(curr_spots[i][2] != 'Z'):
        for ch in dir:
            if ch == 'R':
                curr_spots[i] = paths[curr_spots[i]][1]
            elif ch == 'L':
                curr_spots[i] = paths[curr_spots[i]][0]
                
            result += 1
            if curr_spots[i][2] == 'Z':
                spots_Zs.append(result)
                break            

result = math.lcm(*spots_Zs)

print("CH2: " + str(result))
#