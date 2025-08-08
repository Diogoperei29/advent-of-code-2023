import sys
import re
import functools
from collections import defaultdict, Counter
import math

f = open("input.txt").read().strip()
games = [[x for x in line.split()] for line in f.split('\n')]

card_value = { 
    'A' : 14, 
    'K' : 13, 
    'Q' : 12,
    'J' : 1,
    'T' : 10
}

for i in range(2, 10):
    card_value[str(i)] = i
    
def hand_kind (x):
    tmp_dict = Counter(x)
    sorted_hand_v = sorted(tmp_dict.values(), reverse = True)
            
    # Delete this and change value up top to J = 11 to get CH1
    if 'J' in tmp_dict and len(tmp_dict) > 1:
        max_key = ''
        for ch in x:
            if ch != 'J' and tmp_dict[ch] == sorted_hand_v[0]:
                tmp_dict[max_key] += tmp_dict['J']
                del tmp_dict['J']
                break
        
    if sorted_hand_v == [5]:
        return 6 
    if sorted_hand_v == [4,1]:
        return 5
    if sorted_hand_v == [3,2]:
        return 4
    if sorted_hand_v == [3,1,1]:
        return 3
    if sorted_hand_v == [2,2,1]:
        return 2
    if sorted_hand_v == [2,1,1,1]:
        return 1
    else:
        return 0

def cmp (x, y):
    kind_x = hand_kind(x[0])
    kind_y = hand_kind(y[0])
    
    if hand_kind(x[0]) != hand_kind(y[0]):
        return int(kind_x > kind_y)*2-1
    
    for i in range(0, len(x[0])):
        if x[0][i] == y[0][i]:
            continue
        return int(card_value[x[0][i]] > card_value[y[0][i]])*2-1

# Challenge 2
result = 0
games = sorted(games, key = functools.cmp_to_key(cmp))
for i,(h,b) in enumerate(games):
    result += (i+1) * int(b)

print("CH2: " + str(result))
