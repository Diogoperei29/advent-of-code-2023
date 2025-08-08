import sys
import re
import math
from itertools import combinations
from collections import defaultdict, Counter
from functools import cache, total_ordering
from heapq import heapify, heappush, heappop 
import copy
import time

f = open("input.txt").read().strip()

matrix = [[int(a) for a in line] for line in f.split('\n')]
matrix_y = len(matrix)
matrix_x = len(matrix[0])

PART2 = True
    
def A_star(start_pos, goal_pos):
    
    drr = [(0, -1), (-1, 0), (0, 1), (1, 0)]
    open_list = [(0, start_pos[0], start_pos[1], -99, -99)]
    closed_list = {}
    
    while open_list:
        cost, x, y, _dir, dir_n = heappop(open_list)
        if (x, y, _dir, dir_n) in closed_list:
            continue
        closed_list[(x, y, _dir, dir_n)] = cost
        
        if (x, y) == (goal_pos[0], goal_pos[1]):
            return cost

        for dr, new_dir in enumerate(drr):
            
            nx, ny = x + new_dir[0], y + new_dir[1]

            in_range = (0 <= nx < matrix_x and 0 <= ny < matrix_y)
            not_reverse = ((dr+2)%4 != _dir)
            
            new_dir_n = 1 if dr != _dir else dir_n+1
            part_1_cond = (new_dir_n <= 3)
            part_2_cond = (new_dir_n <= 10 and (dr == _dir or dir_n >=4 or dir_n == -99))
            
            if in_range and not_reverse and (part_2_cond or not PART2) and (part_1_cond or PART2):
                ncost = cost + matrix[ny][nx]
                heappush(open_list, (ncost, nx, ny, dr, new_dir_n))
            
    return cost        

# Challenge 1
result = 0
PART2 = False
st = time.time()
result = A_star((0,0), (matrix_x-1, matrix_y-1))
print("time: ",(time.time()-st)*1000,"ms")
print("CH1: " + str(result))

# Challenge 2
result = 0
PART2 = True
st = time.time()
result = A_star((0,0), (matrix_x-1, matrix_y-1))
print("time: ",(time.time()-st)*1000,"ms")
print("CH2: " + str(result))