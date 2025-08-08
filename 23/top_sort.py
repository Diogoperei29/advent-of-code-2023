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
        self.visited = []
    
    def __lt__(self, other):
        return (self.pos < other.pos)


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

print("All Prepped", len(Links))
#print(decisions, len(decisions))    

def topp_sort(Nodes, Links):
    visited = set()
    sorted_nodes = []
    
    for node in Nodes:
        visit_node(node, visited, sorted_nodes, Links)
    
    return sorted_nodes[::-1]
        
def visit_node(node: Node, visited, sorted_nodes, Links):
    if node not in visited:
        visited.add(node)
        if node.decs == None:
            sorted_nodes.append(node)
            return
        for dr in node.decs:
            other_pos = Links[(node.pos, dr)][1]
            for nd in Nodes:
                if nd.pos == other_pos:
                    other = nd
            assert other != None
            visit_node(other, visited, sorted_nodes, Links)
        sorted_nodes.append(node)
    
def find_longest_path(Nodes, Links):
    Nodes = topp_sort(Nodes, Links)
    dist = defaultdict(lambda: float('-inf'))
    dist[Nodes[0]] = 0
    
    for node in Nodes:
        if node.decs == None:
            continue
        for dr in node.decs:
            other_pos = Links[(node.pos, dr)][1]
            for nd in Nodes:
                if nd.pos == other_pos:
                    other = nd
            assert other != None
            if node.pos not in other.visited:
                dist[other] = max(dist[other], dist[node] + Links[(node.pos, dr)][0])
                other.visited.append(node.pos)
    
    return dist

def BFS(Nodes, Links, start, end):
    
    cache = {}
    longest_walk = 0
    visited = set()
    visited.add(start)
    queue = [(start,0,frozenset(visited))]
    while len(queue) > 0:
        cur_node, steps, visited = queue.pop()
        if cur_node == end:
            if steps > longest_walk:
                longest_walk = steps
            continue
        if cache.get((cur_node,visited),-1) >= steps:
            continue    # already have same or longer path
        cache[(cur_node,visited)] = steps
        new_visited = set(visited)
        new_visited.add(cur_node)
        new_visited = frozenset(new_visited)
        for dr in cur_node.decs:
            other_pos = Links[(cur_node.pos, dr)][1]
            for nd in Nodes:
                if nd.pos == other_pos:
                    other = nd
            assert other != None 
            
            if other in new_visited:
                continue    # in my set of visited nodes
            new_steps = steps + Links[(cur_node.pos, dr)][0]
            if cache.get((other, new_visited),0) >= new_steps:
                continue    # already have same or longer path
            queue.append((other, new_steps, new_visited))
    return longest_walk

# Challenge 1
result = 0
st = time.time()

result = BFS(Nodes, Links, start_node, goal_node)

print("time: ",(time.time()-st)*1000,"ms")
print("CH1: " + str(result))

# Challenge 2
result = 0
#PART2 = True
#st = time.time()
#result = A_star((0,0), (matrix_x-1, matrix_y-1))
#print("time: ",(time.time()-st)*1000,"ms")
#print("CH2: " + str(result))