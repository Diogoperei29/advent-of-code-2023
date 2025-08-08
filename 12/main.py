import sys
import re
import collections
import math
from itertools import combinations
from functools import cache
import time

# CHANGE FOR PART1/2
PART2 = True

f = open("input.txt").read().strip()
data = [[dt for dt in line.split(' ')] for line in f.split('\n')]
tools = [dt[0] for dt in data]
combs = [[int(c) for c in dt[1].split(',')] for dt in data]

# Part 2 Processing - Comment for Part 1
ct = ['?' for i in range(0, len(tools))]
toolsz = list(zip(tools,ct,tools,ct,tools,ct,tools,ct,tools))
tools = [''.join(a) for a in toolsz]
combs = [a+a+a+a+a for a in combs]
#print (combs)

tool, comp = tools[0], combs[0]
# bl = GOOD or '#'
DP = {}

@cache
def get_valid_combs(tool_i, comp_i, defect_curr_len):
    
    # If all tools have been looked at
    if tool_i == len(tool):
        # If next comp and there are no more defects to check (ends with .) => OK
        if comp_i == len(comp) and defect_curr_len == 0:
            return 1
        # If at last comp and at last defect (ends with #) => OK
        elif comp_i == len(comp)-1 and comp[comp_i] == defect_curr_len:
            return 1
        # Not all groups are finished or current group len is too long
        else:
            return 0
        
    ans = 0
    if (tool[tool_i] == '.' or tool[tool_i] == '?'):
        # if tool is '.' or can be ('?') and there are no defects to check, check next tool on same comp_i
        if defect_curr_len == 0:
            ans += get_valid_combs(tool_i+1, comp_i, 0)
            
        # if tool is '.' or can be ('?') has finished checking a group, check next tool on next comp_i    
        if defect_curr_len > 0 and comp_i < len(comp) and comp[comp_i] == defect_curr_len:
            ans += get_valid_combs(tool_i+1, comp_i+1, 0)
    
    # if tool is '#' or can be ('?'), check next tool on same comp_i, and increment defect_curr_len  
    if (tool[tool_i] == '#' or tool[tool_i] == '?'):
        ans += get_valid_combs(tool_i+1, comp_i, defect_curr_len+1) 

    return ans

# Challenge 1/2
result = 0

st = time.time()
for data_n in range(0, len(combs)):
    
    # Set this as global so we can cache
    tool, comp = tools[data_n], combs[data_n]
    get_valid_combs.cache_clear()
    count = get_valid_combs(0, 0, 0)
    
    result += count
print("time: ",(time.time()-st)*1000,"ms")

print("CH2: " if PART2 else "CH1: ", result)
# 21