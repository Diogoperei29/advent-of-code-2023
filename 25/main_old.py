import sys
import re
import math
from itertools import combinations
from collections import defaultdict, Counter
from functools import cache
import copy
import time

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
            wire_conns[this_comp][comp] = -1
        if (comp not in wire_conns):
            wire_conns[comp] = {}
        if (this_comp not in wire_conns[comp]):
            wire_conns[comp][this_comp] = -1

for con in wire_conns:
    print(con, wire_conns[con])

print(len(wires))

def removed_conn(wire_rem, goal_wire, comps_to_explore, comps_explored):
    global wire_conns
    
    # print(comps_to_explore)
    
    res = 0
    while goal_wire in comps_to_explore:
        comps_to_explore.remove(goal_wire)
        res += 1

    if len(comps_to_explore) <= 0:
        return res
    
    new_comps_to_explore = []
    has_children_n = 0
    for comp in comps_to_explore:
        has_children = False
        for sub_comp in wire_conns[comp]:
            if (comp, sub_comp) == wire_rem or (sub_comp, comp) == wire_rem:
                continue
            if sub_comp not in comps_explored or sub_comp in new_comps_to_explore:
                has_children = True
            if sub_comp == goal_wire:
                new_comps_to_explore.append(sub_comp)
            elif sub_comp not in comps_explored and sub_comp not in new_comps_to_explore:
                comps_explored.append(sub_comp)
                new_comps_to_explore.append(sub_comp)
        if has_children:
            has_children_n += 1
    
    if len(new_comps_to_explore) > 0:
        res += removed_conn(wire_rem, goal_wire, new_comps_to_explore, comps_explored)
        # print()
        # print(comps_to_explore, res, has_children_n)
        if res > has_children_n :
            res = has_children_n
    return res

# wire = ('jqt', 'xhk')
# list_to_search = list(wire_conns[wire[1]].keys())
# list_to_search.remove(wire[0])
# aaa = removed_conn(wire, wire[0], [*list_to_search], [wire[1],*list_to_search])
# print(aaa)

for wire in wires:  
    list_to_search = list(wire_conns[wire[1]].keys())
    list_to_search.remove(wire[0])
    aaa = removed_conn(wire, wire[0], [*list_to_search], [wire[1],*list_to_search])
    # if aaa <= 2:
    print(wire, end=" ")
    print(aaa)
        
        
    
    
    
    
# Challenge 1
result = 0




print("CH1: ",str(result))
#

# Challenge 2
result = 0





print("CH2: ",str(result))
#