import sys
import re
import math
from itertools import combinations, product
from collections import defaultdict, Counter
from functools import cache, total_ordering
from heapq import heapify, heappush, heappop 
import copy
import time

f = open("input.txt").read().strip()
PART2 = True
matrix = [[a for a in line] for line in f.split('\n')]
matrix_y = len(matrix)
matrix_x = len(matrix[0])

    # N        W        S       E
drr = [(0, -1), (-1, 0), (0, 1), (1, 0)]

class Node():
    
    def __init__(self, pos=None, decs=None):
        self.decs = decs
        self.pos = pos
    
    def __lt__(self, other):
        return (self.pos < other.pos)

class Link():
    
    def __init__(self, start_node, end_node, cost):
        self.start_node = start_node
        self.end_node = end_node
        self.cost = cost

    def __lt__(self, other):
        return (self.cost < other.cost)

def traverse_path(from_node: Node, dir, decisions):
    global drr, goal_node, matrix_x, matrix_y
    
    if dir == '>':
        curr_pos = (from_node.pos[0] + 1, from_node.pos[1])
    elif dir == 'v':
        curr_pos = (from_node.pos[0], from_node.pos[1] + 1)
    elif dir == '<':
        curr_pos = (from_node.pos[0] - 1, from_node.pos[1])
    elif dir == '^':
        curr_pos = (from_node.pos[0], from_node.pos[1] - 1)
    else:
        assert 1==0    
    
    explored = [from_node.pos]
    while (curr_pos not in decisions.keys()) and curr_pos != goal_node.pos and curr_pos != start_node.pos:
        explored.append(curr_pos)
        old_curr_pos = curr_pos
        for new_dir in drr:
            
            nx, ny = curr_pos[0] + new_dir[0], curr_pos[1] + new_dir[1]
            if (not (0 <= nx < matrix_x and 0 <= ny < matrix_y)):
                continue
            if matrix[ny][nx] == '#' or (nx, ny) in explored:
                continue
            
            curr_pos = (nx, ny)  
            break
        assert old_curr_pos != curr_pos
        old_curr_pos = curr_pos
    
    return len(explored), curr_pos

start_node = Node((1,0), ['v'])
goal_node = Node((matrix_x-2,matrix_y-1))

if PART2:
    for y, line in enumerate(matrix):
        for x, ch in enumerate(matrix):
            if not (1 <= x < matrix_x-1 and 1 <= y < matrix_y-1):
                continue
            slope_counter = 0
            for new_dir in drr:
                nx, ny = x + new_dir[0], y + new_dir[1]
                if matrix[ny][nx] == '>':
                    slope_counter += 1
                elif matrix[ny][nx] == 'v':
                    slope_counter += 1
                elif matrix[ny][nx] == '<':
                    slope_counter += 1
                elif matrix[ny][nx] == '^':
                    slope_counter += 1
            if slope_counter > 1:
                for new_dir in drr:
                    if matrix[y-1][x] == 'v':
                        matrix[y-1][x] = '^'
                    if matrix[y][x-1] == '>':
                        matrix[y][x-1] = '<'
                
decisions = {}
for y, line in enumerate(matrix):
    for x, ch in enumerate(matrix):
        slopes = []
        slope_counter = 0
        for new_dir in drr:
            nx, ny = x + new_dir[0], y + new_dir[1]
            if not (0 <= nx < matrix_x and 0 <= ny < matrix_y) or matrix[y][x] != '.':
                continue
            if matrix[ny][nx] == '>':
                slope_counter += 1
                if(new_dir == (1, 0)):
                    slopes.append('>')
            elif matrix[ny][nx] == 'v':
                slope_counter += 1
                if(new_dir == (0, 1)):
                    slopes.append('v')
            elif matrix[ny][nx] == '<':
                slope_counter += 1
                if(new_dir == (-1, 0)):
                    slopes.append('<')
            elif matrix[ny][nx] == '^':
                slope_counter += 1
                if(new_dir == (0, -1)):
                    slopes.append('^')
        if slope_counter > 1 and len(slopes) > 0:
            decisions[(x, y)] = slopes
            
print(decisions, len(decisions))

Nodes = [start_node, goal_node]
Links = {}
for pos in decisions:
    decs = []
    for dec in decisions[pos]:
        decs.append(dec)
    Nodes.append(Node(pos, decs))

print("Getting links")

for nd in Nodes:
    if nd == goal_node:
        continue
    #print(nd.pos)
    for dec in nd.decs:
        cost, final_node_pos = traverse_path(nd, dec, decisions)
        Links[(nd.pos, dec)] = (cost, final_node_pos)
        
print("All Prepped")
#print(decisions, len(decisions))    

def A_star(start_node: Node, goal_node: Node, Nodes, Links):
    
    open_list = [(0, start_node, [start_node.pos])]
    closed_list = []
    finished_scores = []
    
    while open_list:
        curr_cost, curr_node, nodes_visited = heappop(open_list)
        print(curr_node.pos, nodes_visited, curr_cost)
        
        if (curr_node, nodes_visited) in closed_list:
            continue
        
        closed_list.append((curr_node, nodes_visited))
        
        if curr_node.pos == goal_node.pos:
            #return -curr_cost
            finished_scores.append(curr_cost)
            continue
        
        print(curr_node.decs)
        heap_size = len(open_list)
        for dr in curr_node.decs:
            next_node = None
            for nod in Nodes:
                if nod.pos == Links[curr_node.pos, dr][1]:
                    next_node = nod
            assert next_node != None
            if next_node.pos in nodes_visited:
                continue
            next_nodes_visited = copy.deepcopy(nodes_visited)
            next_nodes_visited.append(next_node.pos)
            print("tr", (curr_cost+Links[curr_node.pos, dr][0], next_node.pos))
            
            heappush(open_list, (curr_cost+Links[curr_node.pos, dr][0], next_node, next_nodes_visited))
        if len(open_list) == heap_size:
            print("dead node")
    print(finished_scores)
    return (-min(finished_scores))            
    assert 1==0     


# def visualize(matrix, points):
#     d = open("visualization.txt", "w", encoding="utf-8")
#     for y, line in enumerate(matrix):
#         for x, ch in enumerate(line):
#             if (x, y) in points:
#                 d.write('O')
#             else:
#                 d.write(ch[0])
#         d.write('\n')

# Challenge 1
result = 0
PART2 = False
st = time.time()

result = A_star(start_node, goal_node, Nodes, Links)
#print(path)
#visualize(matrix, path)

print("time: ",(time.time()-st)*1000,"ms")
print("CH1: " + str(result))

# Challenge 2
result = 0
#PART2 = True
#st = time.time()
#result = A_star((0,0), (matrix_x-1, matrix_y-1))
#print("time: ",(time.time()-st)*1000,"ms")
#print("CH2: " + str(result))