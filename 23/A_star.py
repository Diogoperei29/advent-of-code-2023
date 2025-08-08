import sys
import re
import math
from itertools import combinations
from collections import defaultdict, Counter
from functools import cache, total_ordering
from heapq import heapify, heappush, heappop 
import copy
import time

f = open("test_input.txt").read().strip()

matrix = [[a for a in line] for line in f.split('\n')]
matrix_y = len(matrix)
matrix_x = len(matrix[0])

class Node():
    
    def __init__(self, parent=None, pos=None, dir_ = None,g=0,h=0,f=0):
        self.parent = parent
        self.pos = pos
        self.dir_ = dir_

        self.g = g
        self.h = h
        self.f = f

    def __lt__(self, other):
        if self.f != other.f:
            return self.f < other.f
        return self.pos < other.pos
#PART2 = True
    
def A_star(start_pos, goal_pos):
    
          # N        W        S       E
    drr = [(0, -1), (-1, 0), (0, 1), (1, 0)]
    start_node = Node(None, start_pos, 2, 0)
    open_list = [start_node]
    closed_list = []
    
    while open_list:
        curr_node = heappop(open_list)
        #print(curr_node.pos)
        if curr_node in closed_list:
            continue
        closed_list.append(curr_node)
        
        if curr_node.pos == (goal_pos[0], goal_pos[1]):
            path = []
            this_node = curr_node
            while this_node != start_node:
                this_node = this_node.parent
                path.append(this_node.pos)

            return path

        for dr, new_dir in enumerate(drr):
            (x, y) = curr_node.pos
            nx, ny = x + new_dir[0], y + new_dir[1]
            if not (0 <= nx < matrix_x and 0 <= ny < matrix_y):
                continue
            
            is_wall = (matrix[ny][nx] == '#')
            not_reverse = ((dr+2)%4 != curr_node.dir_)
            going_oppose_to_slope = ((dr == 0 and matrix[ny][nx] == 'v') or (dr == 1 and matrix[ny][nx] == '>'))
            going_oppose_to_slope = False
            #new_dir_n = 1 if dr != _dir else dir_n+1
            #part_1_cond = (new_dir_n <= 3)
            #part_2_cond = (new_dir_n <= 10 and (dr == _dir or dir_n >=4 or dir_n == -99))
            
            if not_reverse and not is_wall and not going_oppose_to_slope :
                g = - ((goal_pos[0]-x )+(goal_pos[1]-y ))
                h = 0- ((goal_pos[0]-nx)+(goal_pos[1]-ny))
                #print("   ", (nx, ny), g+h)
                #(goal_pos[0]-nx)**2+(goal_pos[1]-ny)**2
                heappush(open_list, Node(curr_node, (nx, ny), dr, g, h, g+h))
                
    assert 1==0         

def visualize(matrix, points):
    d = open("visualization.txt", "w", encoding="utf-8")
    for y, line in enumerate(matrix):
        for x, ch in enumerate(line):
            if (x, y) in points:
                d.write('O')
            else:
                d.write(ch[0])
        d.write('\n')

# Challenge 1
result = 0
PART2 = False
st = time.time()

path = A_star((1,0), (matrix_x-1-1, matrix_y-1))
#print(path)
visualize(matrix, path)
result = len(path)

print("time: ",(time.time()-st)*1000,"ms")
print("CH1: " + str(result))

# Challenge 2
result = 0
#PART2 = True
#st = time.time()
#result = A_star((0,0), (matrix_x-1, matrix_y-1))
#print("time: ",(time.time()-st)*1000,"ms")
#print("CH2: " + str(result))