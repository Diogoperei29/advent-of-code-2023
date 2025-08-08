import sys
import re
import math
from itertools import combinations
from collections import defaultdict, Counter
from functools import cache
import copy
import time

f = open("input.txt").read().strip()
matrix = [[a for a in line] for line in f.split('\n')]
drr = [(0,1),(1,0),(0,-1),(-1,0)]
big_matrix = [[a for a in line]+[a for a in line]+[a for a in line]+[a for a in line]+[a for a in line] for line in f.split('\n')]+[[a for a in line]+[a for a in line]+[a for a in line]+[a for a in line]+[a for a in line] for line in f.split('\n')]+[[a for a in line]+[a for a in line]+[a for a in line]+[a for a in line]+[a for a in line] for line in f.split('\n')]+[[a for a in line]+[a for a in line]+[a for a in line]+[a for a in line]+[a for a in line] for line in f.split('\n')]+[[a for a in line]+[a for a in line]+[a for a in line]+[a for a in line]+[a for a in line] for line in f.split('\n')]
matrix_h = len(matrix)
matrix_l = len(matrix[0]) # IS THE SAME
print("sizes", matrix_l, matrix_h)

def run_through_matrix_from(matrix, x, y,limit=1e9):
    incs = []
    xx = 0
    increase = -1
    odd_steps = [(x, y)]
    even_steps = [(x, y)]
    while increase != 0 and xx < limit:
        new_even_steps = []
        new_odd_steps = []
        
        steps = even_steps if xx % 2 != 0 else odd_steps
        for step in steps:

            for dr in drr:
                new_x, new_y = step[0] + dr[0], step[1] + dr[1]
                
                if not (0 <= new_x < matrix_l and 0 <= new_y < matrix_h):
                    continue
                
                if matrix[new_y][new_x] != '#':

                    if xx % 2 == 0:
                        if (new_x, new_y) not in even_steps and (new_x, new_y) not in new_even_steps:
                            new_even_steps.append((new_x, new_y))
                    else:
                        if (new_x, new_y) not in odd_steps and (new_x, new_y) not in new_odd_steps:
                            new_odd_steps.append((new_x, new_y))
        #time.sleep(1)                    
        if xx % 2 == 0:
            increase = len(new_even_steps)
            if increase != 0:
                incs.append(increase)
            even_steps = new_even_steps
        else:
            increase = len(new_odd_steps)
            if increase != 0:
                incs.append(increase)
            odd_steps = new_odd_steps
        xx += 1
    
    return incs
    

def big_visualize(matrix, points):
    d = open("visualization.txt", "w", encoding="utf-8")
    for y, line in enumerate(matrix):
        for x, ch in enumerate(line):
            if (x-matrix_l*2, y-matrix_h*2) in points:
                d.write('O')
            else:
                d.write(ch[0])
        d.write('\n')
        
def visualize(matrix, points):
    d = open("visualization.txt", "w", encoding="utf-8")
    for y, line in enumerate(matrix):
        for x, ch in enumerate(line):
            if (x, y) in points:
                d.write('O')
            else:
                d.write(ch[0])
        d.write('\n')

def find_S_pos(matrix):
    for y, line in enumerate(matrix):
        for x, ch in enumerate(line):
            if ch == 'S':
                return (x, y)
            



# Challenge 1

S_pos = find_S_pos(matrix)

PART1_EX = run_through_matrix_from(matrix, *S_pos, 64)
incs = PART1_EX
print(len(incs))
result = (1 if len(incs)%2 == 0 else 0) + sum([x for i, x in enumerate(incs) if i%2 != len(incs)%2])
print("CH1: ", str(result))

# Challenge 2

GOAL = 26501365 # -> even
GOAL_IS_EVEN = (GOAL%2 == 0)
print(matrix_h)
REST = (GOAL - ((matrix_h-1) // 2)) % matrix_h + matrix_h
FULL_BEFORE_REST = (GOAL - ((matrix_h-1) // 2)) // matrix_h - 1
print(REST, FULL_BEFORE_REST)

n_full_even = 0 if not GOAL_IS_EVEN else 1
n_full_odd = 0 if GOAL_IS_EVEN else 1

for n in range(0, FULL_BEFORE_REST):
    if GOAL_IS_EVEN:
        if n%2 == 0:
            n_full_odd += 4*(n+1)
        else:
            n_full_even += 4*(n+1)
    else:
        if n%2 == 0:
            n_full_even += 4*(n+1)
        else:
            n_full_odd += 4*(n+1)
print(n_full_even, n_full_odd)
DP = {}
# S_POS ENTRY
DP[(S_pos[0], S_pos[1])] = run_through_matrix_from(matrix, S_pos[0], S_pos[1])

DP[(0, 0)] = run_through_matrix_from(matrix, 0, 0, REST)
DP[(S_pos[0], 0)] = run_through_matrix_from(matrix, S_pos[0], 0, REST)
DP[(matrix_l-1, 0)] = run_through_matrix_from(matrix, matrix_l-1, 0, REST)
DP[(0, S_pos[1])] = run_through_matrix_from(matrix, 0, S_pos[1], REST)
DP[(matrix_l-1, S_pos[1])] = run_through_matrix_from(matrix, matrix_l-1, S_pos[1], REST)
DP[(0, matrix_h-1)] = run_through_matrix_from(matrix, 0, matrix_h-1, REST)
DP[(S_pos[0], matrix_h-1)] = run_through_matrix_from(matrix, S_pos[0], matrix_h-1, REST)
DP[(matrix_l-1, matrix_h-1)] = run_through_matrix_from(matrix, matrix_l-1, matrix_h-1, REST)

incs = run_through_matrix_from(matrix, 0, 0) # incs of full run without stop

aa, bb = 0,0
zzz = 0
for y, line in enumerate(matrix):
    for x, ch in enumerate(line):
        if ch != '#':
            if zzz%2 == 0:
                aa += 1
            else:
                bb += 1
        zzz += 1

print(aa,bb)
full_plots_if_even = aa# 1+ sum([x for i, x in enumerate(incs) if i%2 != 0])
full_plots_if_odd = bb#sum([x for i, x in enumerate(incs) if i%2 == 0])
print(full_plots_if_even, full_plots_if_odd)

result = 0
result += full_plots_if_even*n_full_even + full_plots_if_odd*n_full_odd
for d in DP:
    incs = DP[d]
    plots = (1 if GOAL_IS_EVEN else 0) + sum([x for i, x in enumerate(incs) if i%2 != GOAL%2])
    if d in [(0, 0), (matrix_l-1, 0), (0, matrix_h-1), (matrix_l-1, matrix_h-1)]:
        result += FULL_BEFORE_REST*plots
    else:
        result += plots

if GOAL_IS_EVEN:
    result += 1
# print(incs)
# result = (1 if GOAL%2 == 0 else 0) + sum([x for i, x in enumerate(incs) if i%2 != GOAL%2])
print("CH2: ", str(result))



#

# Challenge 2
result = 0





print("CH2: ",str(result))
# 630661863455116
# 630904361900317