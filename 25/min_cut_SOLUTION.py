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
wire_conns = {}
wires = []
for line in f.splitlines():
    this_comp = line.split(':')[0]
    other_comps = line.split(':')[1][1:].split()
    for comp in other_comps:
        if (this_comp, comp) not in wires and (comp, this_comp) not in wires:
            wires.append((this_comp, comp))
        if (this_comp not in wire_conns):
            wire_conns[this_comp] = {}
        if (comp not in wire_conns[this_comp]):
            wire_conns[this_comp][comp] = 1
        if (comp not in wire_conns):
            wire_conns[comp] = {}
        if (this_comp not in wire_conns[comp]):
            wire_conns[comp][this_comp] = 1

for con in wire_conns:
    print(con, wire_conns[con])

print("wires len",len(wires))



def BFS(start, end, parent, def_wire_conns):
    
    queue = [start]
    visited = [start]
    while queue:
        node = queue.pop(0)
        for adjacent in def_wire_conns[node]:
            if adjacent not in visited and def_wire_conns[node][adjacent] > 0:
                visited.append(adjacent)
                queue.append(adjacent)
                parent[adjacent] = node

    return (end in visited)

def group_DFS(start, def_wire_conns):
    
    queue = [start]
    visited = [start]
    while queue:
        node = queue.pop(0)
        for adjacent in def_wire_conns[node]:
            if adjacent not in visited and def_wire_conns[node][adjacent] > 0:
                visited.append(adjacent)
                queue.append(adjacent)

    return visited

def DFS(curr_node, visited, def_wire_conns):
    
    visited.append(curr_node)
    for adjacent in def_wire_conns[curr_node]:
        if adjacent not in visited and def_wire_conns[curr_node][adjacent] > 0:
            DFS(adjacent, visited, def_wire_conns)

def get_subgroups(def_wire_conns):
    
    u = next(iter(def_wire_conns))
    
    group_1 = group_DFS(u, def_wire_conns)
    
    for wr in def_wire_conns:
        if wr not in group_1:
            v = wr
            break
    
    group_2 = group_DFS(v, def_wire_conns)
    
    print(group_1, len(group_1))
    print(group_2, len(group_2))
    print(len(group_1)*len(group_2))
    
    

def minCut(start, end, def_wire_conns):
    
    parent = {}
    max_flow = 0
    while BFS(start, end, parent, def_wire_conns):
        max_flow += 1 # Capacity of all links is 1.0
        if max_flow > 3:
            return False
        source = end
        while(source != start):
            sink = parent[source]
            def_wire_conns[sink][source] = 0
            def_wire_conns[source][sink] = 0
            source = parent[source]
            
    visited_by_DFS = []        
    DFS(start, visited_by_DFS, def_wire_conns)
    print(max_flow)
    if max_flow > 3:
        return False
    else:
        for wire in wire_conns:
            for wire_to in wire_conns[wire]:
                if wire_conns[wire][wire_to] == 1 and \
                def_wire_conns[wire][wire_to] <= 0 and \
                wire in visited_by_DFS:

                    print(f'{wire} to {wire_to}')
        get_subgroups(def_wire_conns)
        return True
                 
# Challenge 1
result = 0

wire_combs = list(combinations(list(wire_conns.keys()), 2))
print( len(wire_combs))

curr = 0
for wirecomb in wire_combs:
    print(wirecomb[0], wirecomb[1])
    found = minCut(wirecomb[0], wirecomb[1], copy.deepcopy(wire_conns))
    if found:
        break
# print(wire_conns)

print("CH1: ",str(result))
#

# Challenge 2
result = 0





print("CH2: ",str(result))
#