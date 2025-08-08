import sys
import re
import math
from itertools import combinations
from collections import defaultdict, Counter
from functools import cache
import copy
import time

# CHANGE FOR PART 1/2
PART2 = True

f = open("input.txt").read().strip() 
drr = ['R', 'D', 'L', 'U']
if PART2:
    data = [[drr[int(line.split()[2][7])], int(line.split()[2][2:7], 16)] for line in f.split('\n')]
else:
    data = [[line.split()[0], int(line.split()[1])] for line in f.split('\n')]

# Challenge 2
top_edges = []
x, y = 0, 0
for d_i, dt in enumerate(data):
    
    if d_i % 2 != 0:
        continue
    
    if not top_edges:
        top_edges.append([dt[1], 0, True if dt[0] == 'L' else False])
        continue
    
    y = y+data[d_i-1][1] if data[d_i-1][0] == 'D' else y-data[d_i-1][1]
    
    if (dt[0] == 'R' and (data[d_i-1][0] == 'U' and data[d_i+1][0] == 'D')) or \
       (dt[0] == 'L' and (data[d_i-1][0] == 'D' and data[d_i+1][0] == 'U')):
        length = dt[1]+1
    elif(dt[0] == 'L' and (data[d_i-1][0] == 'U' and data[d_i+1][0] == 'D'))or \
        (dt[0] == 'R' and (data[d_i-1][0] == 'D' and data[d_i+1][0] == 'U')):
        length = dt[1]-1
    else:
        length = dt[1]
        
    zone = True if dt[0] == 'L' else False
    # TOP_EDGES: [length_of_edge, rel_y to start, zone in/out(bool)]
    top_edges.append([length, y, zone])

min_y = abs(min([edge[1] for edge in top_edges]))
result = 0
for edge in top_edges:
    area = (edge[1]+min_y+1)*edge[0] if edge[2] else (edge[1]+min_y)*edge[0]
    result = result + area if edge[2] else result - area
    
print("CH1: ",str(result))