import sys
import re
import math
from itertools import combinations
from collections import defaultdict, Counter
from functools import cache
import copy
import time

f = open("input.txt").read().strip()

modules = {}
# Parse Modules
for line in f.split('\n'):
    typ = line.split()[0][0] if line.split()[0] != 'broadcaster' else 'broadcaster'
    name = line.split()[0][1:]  if line.split()[0] != 'broadcaster' else 'broadcaster'
    inputs = {} if typ != 'broadcaster' else 'button'
    state = [False] if typ == '%' or typ == 'broadcaster' else []
    old_value = False if typ == '%' else None
    outputs = [(txt[0:] if txt[-1] != ',' else txt[0:-1]) for txt in line.split()[2:]]
    
    modules[name] = {'name': name, 'type': typ, 'inputs':inputs, 'state':state, 'old_value':old_value, 'outputs':outputs}
    
# Fill Inputs    
for mod in modules:
    if modules[mod]['type'] == '&' or modules[mod]['type'] == '%' or modules[mod]['type'] == 'broadcaster':
        for out in modules[mod]['outputs']:
            if out not in modules:
                continue
            if modules[out]['type'] == '&':
                modules[out]['inputs'][mod] = False

full_modules = copy.deepcopy(modules)

# Fill Inputs    
for mod in full_modules:
    if full_modules[mod]['type'] == '&' or full_modules[mod]['type'] == '%' or full_modules[mod]['type'] == 'broadcaster':
        for out in full_modules[mod]['outputs']:
            if out not in full_modules:
                continue
            full_modules[out]['inputs'][mod] = False
            
# GOALS = {} 
# GOALS['zg'] = {'vm': True, 'lm': True, 'jd': True, 'fv': True}
# for goal in GOALS['zg']:
#     current_val = GOALS['zg'][goal]
#     if full_modules[goal]['type'] == '&':
#         pass


                
            
#print(full_modules)

# Flip-flop - def = off - if high=ignored/end - if low=flips last
# Conjunction - remember ech input - def=low for all - if all high: sends low, otherwise: sends high
# broadcast sends to all - recvs from button initial
# button sends low to broadcast
# PROCESS ALL BEFORE PROCESSING INPUTS
# modules[name] = [typ, inputs, state, outputs]


# Challenge 1
result = 0
res_high = 0
res_low = 0

def add_to_res(state):
    global res_high, res_low
    if state:
        res_high += 1
    else:
        res_low += 1
        


count = 0
for xxx in range(0, 1000):
    modules_to_check = ['broadcaster']
    add_to_res(False) # From button to broadcaster
    while modules_to_check:
        new_modules_to_check = []
        for curr_module in modules_to_check:
            if modules[curr_module]['type'] == 'broadcaster':
                for out in modules[curr_module]['outputs']:
                    add_to_res(False)
                    #print(curr_module, '-Low->' if not False else '-High->', out)
                    if out not in modules:
                        continue
                    modules[out]['inputs'][curr_module] = False
                    new_modules_to_check.append(out)
                    
            if modules[curr_module]['type'] == '%':
                
                this_input = None
                del_input = None
                for input in modules[curr_module]['inputs']:
                    if modules[curr_module]['inputs'][input] != None:
                        if modules[curr_module]['inputs'][input] == True:
                            modules[curr_module]['inputs'][input] = None
                            continue

                        new_state = not modules[curr_module]['old_value']
                        for out in modules[curr_module]['outputs']:
                            add_to_res(new_state)
                            #print(curr_module, '-Low->' if not new_state else '-High->', out)

                            if out not in modules:
                                continue
                            modules[out]['inputs'][curr_module] = new_state
                            new_modules_to_check.append(out)
                        
                        modules[curr_module]['old_value'] = not modules[curr_module]['old_value']
                    break
                
                modules[curr_module]['inputs'] = {}
                
            if modules[curr_module]['type'] == '&':
                new_state = False
                for input in modules[curr_module]['inputs']:
                    if modules[curr_module]['inputs'][input] != True:
                        new_state = True
                
                for out in modules[curr_module]['outputs']:
                    add_to_res(new_state)
                    if out == 'vm' and new_state == True:
                        print("AAA", count)
                    if out == 'lm' and new_state == True:
                        print("BBB", count)
                    if out == 'jd' and new_state == True:
                        print("CCC", count)
                    if out == 'fv' and new_state == True:
                        print("DDD", count)
                    #print(curr_module, '-Low->' if not new_state else '-High->', out)
                        
                    if out not in modules:
                        continue
                    modules[out]['inputs'][curr_module] = new_state
                    new_modules_to_check.append(out)
        #print()        
        modules_to_check = new_modules_to_check
    count += 1
    #print(count)
        
result = res_high* res_low
print("CH1: ",str(result))
#

# Challenge 2
result = 0






print("CH2: ",str(result))
#