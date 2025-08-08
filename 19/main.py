import sys
import re
import math
from itertools import combinations
from collections import defaultdict, Counter
from functools import cache
import copy
import time

f = open("input.txt").read().strip()
workflow_lines = f.split('\n\n')[0]
item_lines = f.split('\n\n')[1]
workflows = {}
items = []

def parse_workflows(workflows):
    # {[[cat, > or <, value, res] OR [res] ...], ...}
    for line in workflow_lines.split('\n'):
        name = line.split('{')[0]
        workflows[name] = []
        conditions = line.split('{')[1][:-1]
        for condition in conditions.split(','):
            if len(condition.split('<')) >= 2:
                workflows[name].append([condition.split('<')[0], '<', int(condition.split('<')[1].split(':')[0]), condition.split('<')[1].split(':')[1]])
            elif len(condition.split('>')) >= 2:
                workflows[name].append([condition.split('>')[0], '>', int(condition.split('>')[1].split(':')[0]), condition.split('>')[1].split(':')[1]])
            else:
                workflows[name].append([condition])
    return workflows

def parse_items(items):
    for item in item_lines.split('\n'):
        cats = item[1:-1].split(',')
        items.append({'x':int(cats[0][2:]), 'm':int(cats[1][2:]), 'a':int(cats[2][2:]), 's':int(cats[3][2:])})
    return items

def calc_items(curr_wf_, items: list):
    result = 0
    
    for item in items:
        curr_wf = curr_wf_
        while curr_wf != 'A' and curr_wf !='R':
            for cat in workflows[curr_wf]:
                if len(cat) == 1:
                    curr_wf = cat[0]
                    break
                
                if cat[1] == '<' and item[cat[0]] < cat[2] or \
                   cat[1] == '>' and item[cat[0]] > cat[2]:
                    curr_wf = cat[3]
                    break
                
        if curr_wf == 'A':
            result += (item['x'] + item['m'] + item['a'] + item['s'])
    return result

def get_split_interval(items: dict, cat, comp, v):
    items_b, items_f = items.copy(), items.copy()
    
    new_item_b = [items[cat][0], v-1] if comp == '<' else [items[cat][0], v]
    items_b[cat] = new_item_b
    new_item_f = [v, items[cat][1]] if comp == '<' else [v+1, items[cat][1]]
    items_f[cat] = new_item_f
    return items_b, items_f

def calc_interval(curr_wf, items :dict):

    if curr_wf == 'A':
        return (items['x'][1]-items['x'][0]+1)*(items['m'][1]-items['m'][0]+1)*(items['a'][1]-items['a'][0]+1)*(items['s'][1]-items['s'][0]+1)
    elif curr_wf == 'R':
        return 0
    
    result = 0
    curr_items = items.copy()
    for cat in workflows[curr_wf]:
        if len(cat) == 1:
            result += calc_interval(cat[0], curr_items)
            break
        
        items_b, items_f = get_split_interval(curr_items, cat[0], cat[1], cat[2])
        
        if cat[1] == '<':
            in_items = items_b
            out_items = items_f
        elif cat[1] == '>':
            in_items = items_f
            out_items = items_b
            
        curr_items = out_items
        result += calc_interval(cat[3], in_items)
    
    return result   
 
# Challenge 1
workflows = parse_workflows(workflows)
items = parse_items(items)
result = 0
st = time.time()
result = calc_items('in', items)
print("time: ",(time.time()-st)*1000,"ms")            
print("CH1: ",str(result))
           
# Challenge 2
items = {'x':[1, 4000], 'm':[1, 4000], 'a':[1, 4000], 's':[1, 4000]}

result = 0
st = time.time()
result = calc_interval('in', items)
print("time: ",(time.time()-st)*1000,"ms")            
print("CH2: ",str(result))