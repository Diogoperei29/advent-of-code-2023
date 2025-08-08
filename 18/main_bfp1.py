import sys
import re
import math
from itertools import combinations
from collections import defaultdict, Counter
from functools import cache
import copy
import time

sys.setrecursionlimit(999999999)

f = open("test_input.txt").read().strip()
drr = [(1, 0), (0, 1), (-1, 0), (0, -1)]
data = [[line.split()[0], int(line.split()[1]), line.split()[2]] for line in f.split('\n')]

def visualize(matrix):
    d = open("visualization.txt", "w", encoding="utf-8")
    for line in matrix:
        for ch in line:
            d.write(ch[0])
        d.write('\n')

def fill_matrix(matrix: list, data: list):
    x, y = 0, 0
    for dt in data:
        
        if dt[0] == 'D':
            for yc in range(0, dt[1]):
                if y+1 >= len(matrix):
                    matrix.append(['.' for i in range(0, len(matrix[0]))])
                matrix[y+1][x] = '#'
                y += 1
        
        if dt[0] == 'U':
            for yc in range(0, dt[1]):
                if y-1 < 0:
                    matrix.insert(0, ['.' for i in range(0, len(matrix[0]))])
                    y += 1
                matrix[y-1][x] = '#'
                y -= 1
                
        if dt[0] == 'R':
            for xc in range(0, dt[1]):
                if x+1 >= len(matrix[0]):
                    for i in range(0, len(matrix)):
                        matrix[i].append('.')
                matrix[y][x+1] = '#'
                x += 1
        
        if dt[0] == 'L':
            for xc in range(0, dt[1]):
                if x-1 < 0:
                    for i in range(0, len(matrix)):
                        matrix[i].insert(0, '.')
                    x += 1    
                matrix[y][x-1] = '#'
                x -= 1
    return matrix
            
def find_group_st_pos(matrix, mat_h, mat_l):
    for y in range(0, mat_h):
        for x in range(0, mat_l):
            if not (0 <= x-2 and x < mat_l):
                continue  
            if matrix[y][x] == '.' and matrix[y][x-1] == '#' and matrix[y][x-2] == '.':
                return x, y

def fill_inside_matrix(gx, gy, matrix, mat_h, mat_l):
    
    for dir in drr:
        nx, ny = gx+dir[0], gy+dir[1]
        if (0 <= nx < mat_l and 0 <= ny < mat_h):
            if matrix[ny][nx] == '.':
                matrix[ny][nx] = '#'
                matrix = fill_inside_matrix(nx, ny, matrix, mat_h, mat_l)
    return matrix
# Challenge 1
result = 0
matrix = [['#']]
fill_matrix(matrix, data)        
mat_h = len(matrix)
mat_l = len(matrix[0])
gx, gy = find_group_st_pos(matrix, mat_h, mat_l)
fill_inside_matrix(gx, gy, matrix, mat_h, mat_l)
for y in range(0, mat_h):
    for x in range(0, mat_l): 
        if matrix[y][x] == '#':
            result += 1

           
visualize(matrix)
    #in_range = (0 <= nx < matrix_x and 0 <= ny < matrix_y)



print("CH1: ",str(result))
#

# Challenge 2
result = 0





print("CH2: ",str(result))
#