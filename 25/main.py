import sys
import re
import math
from itertools import combinations
from collections import defaultdict, Counter
from functools import cache
import copy
import time

f = open("test_input.txt").read().strip()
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

# Challenge 1
result = 0

goal = 'jqt'
explored_comps = ['jqt']
comps_to_explore = ['jqt']
while comps_to_explore:
    print(comps_to_explore, end="")
    new_comps_to_explore = []
    for comp in comps_to_explore:
        has_children = False
        for next_comp in wire_conns[comp]:

            if next_comp == goal:
                print("here",end='')
                result += 1
                continue
            
            if next_comp not in explored_comps and next_comp not in new_comps_to_explore:
                explored_comps.append(next_comp)
                new_comps_to_explore.append(next_comp)
    print()
    comps_to_explore = new_comps_to_explore

print("CH1: ",str(result))
#

# Challenge 2
result = 0





print("CH2: ",str(result))
#