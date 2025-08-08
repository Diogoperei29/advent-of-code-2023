import sys
import re
import math
from itertools import combinations
from collections import defaultdict, Counter
from functools import cache
import copy
import time

sys.setrecursionlimit(9999999)

f = open("input.txt").read().strip()
matrix = [[a for a in line] for line in f.split('\n')]

dir = { 
    'N': ( 0, -1),
    'E': ( 1,  0),
    'S': ( 0,  1),
    'W': (-1,  0)
    }

def is_out_of_bounds(matrix, curr_pos):
    if curr_pos[0] < 0 or curr_pos[0] >= len(matrix[0]):
        return True
    if curr_pos[1] < 0 or curr_pos[1] >= len(matrix):
        return True
    return False

def add_to_energ_pos(matrix, energ_pos: dict, pos, inc):
    
    if is_out_of_bounds(matrix, pos):
        return energ_pos, False
    
    if pos not in energ_pos.keys():
        energ_pos[pos] = [inc]
    elif inc not in energ_pos[pos]:
        energ_pos[pos].append(inc)
    else:
        return energ_pos, False
    
    return energ_pos, True



def next_ray(matrix :list, energ_pos :dict, curr_pos :tuple, inc_pos:tuple):
    
    x, y = curr_pos[0], curr_pos[1]
    
    if is_out_of_bounds(matrix, curr_pos):
        return
    
    if (matrix[y][x] == '\\' and (dir['E']==inc_pos)) or \
       (matrix[y][x] == '/' and (dir['W']==inc_pos)):
        nx, ny = x+dir['S'][0], y+dir['S'][1]
        energ_pos, can_go_next = add_to_energ_pos(matrix, energ_pos, (nx, ny), dir['S']) 
        if can_go_next: 
            next_ray(matrix, energ_pos, (nx, ny) , dir['S'])

    elif (matrix[y][x] == '\\' and (dir['W']==inc_pos)) or \
       (matrix[y][x] == '/' and (dir['E']==inc_pos)):
        nx, ny = x+dir['N'][0], y+dir['N'][1]
        energ_pos, can_go_next = add_to_energ_pos(matrix, energ_pos, (nx, ny), dir['N']) 
        if can_go_next:
            next_ray(matrix, energ_pos, (nx, ny) , dir['N'])
    
    elif (matrix[y][x] == '\\' and (dir['S']==inc_pos)) or \
       (matrix[y][x] == '/' and (dir['N']==inc_pos)):
        nx, ny = x+dir['E'][0], y+dir['E'][1]
        energ_pos, can_go_next = add_to_energ_pos(matrix, energ_pos, (nx, ny), dir['E']) 
        if can_go_next:
            next_ray(matrix, energ_pos, (nx, ny) , dir['E'])
    
    elif (matrix[y][x] == '\\' and (dir['N']==inc_pos)) or \
       (matrix[y][x] == '/' and (dir['S']==inc_pos)):
        nx, ny = x+dir['W'][0], y+dir['W'][1]
        energ_pos, can_go_next = add_to_energ_pos(matrix, energ_pos, (nx, ny), dir['W']) 
        if can_go_next:
            next_ray(matrix, energ_pos, (nx, ny) , dir['W'])

    elif (matrix[y][x] == '-' and (dir['N']==inc_pos or dir['S']==inc_pos)) or \
       (matrix[y][x] == '|' and (dir['E']==inc_pos or dir['W']==inc_pos)):
           
        if matrix[y][x] == '-':
            nx, ny = x+dir['E'][0], y+dir['E'][1]
            energ_pos, can_go_next = add_to_energ_pos(matrix, energ_pos, (nx, ny), dir['E'])
            if can_go_next: 
                next_ray(matrix, energ_pos, (nx, ny) , dir['E'])
            
            nx, ny = x+dir['W'][0], y+dir['W'][1]
            energ_pos, can_go_next = add_to_energ_pos(matrix, energ_pos, (nx, ny), dir['W'])
            if can_go_next: 
                next_ray(matrix, energ_pos, (nx, ny) , dir['W'])
            
        if matrix[y][x] == '|':
            nx, ny = x+dir['N'][0], y+dir['N'][1]
            energ_pos, can_go_next = add_to_energ_pos(matrix, energ_pos, (nx, ny), dir['N'])
            if can_go_next: 
                next_ray(matrix, energ_pos, (nx, ny) , dir['N'])
            
            nx, ny = x+dir['S'][0], y+dir['S'][1]
            energ_pos, can_go_next = add_to_energ_pos(matrix, energ_pos, (nx, ny), dir['S'])
            if can_go_next: 
                next_ray(matrix, energ_pos, (nx, ny) , dir['S'])
  
    else :
        
        nx, ny = x+inc_pos[0], y+inc_pos[1]
        energ_pos, can_go_next = add_to_energ_pos(matrix, energ_pos, (nx, ny), inc_pos) 
        if can_go_next:
            next_ray(matrix, energ_pos, (nx, ny) , inc_pos)
    
    return energ_pos



# Challenge 1
result = 0
#energ_pos[(0, 0)] =  [dir['E']]
starts = []
for i in range(0, len(matrix[0])):
    starts.append([(i, 0), dir['S']])
    starts.append([(i, len(matrix)-1), dir['N']])
    
for i in range(0, len(matrix)):
    starts.append([(0, i), dir['E']])
    starts.append([(len(matrix[0])-1, i), dir['W']])

for start in starts:
    energ_pos = {}
    energ_pos[start[0]] =  [start[1]]
    energ_pos = next_ray(matrix, energ_pos, start[0], start[1])

    tmp = 0
    for y in range(len(matrix)):
        for x in range(len(matrix[0])):
            if (x, y) in energ_pos.keys():
                tmp += 1
                
    if tmp > result:
        result = tmp

print("CH1: " + str(result))
#

# Challenge 2
result = 0





print("CH2: " + str(result))
#