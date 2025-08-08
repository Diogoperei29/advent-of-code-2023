import sys
import re
import math
from itertools import combinations
from collections import defaultdict, Counter
from functools import cache
import copy
import time

f = open("input.txt").read().strip()
strings = [txt for txt in f.split(',')]

def dash(boxes: dict, box: int, txt: str):
    if box in boxes.keys():
        for lens in boxes[box]:
            if lens[0] == txt:
                boxes[box].remove(lens)
    return boxes

def equals(boxes: dict, box: int, txt: str, focal: int):
    if box in boxes.keys():
        Changed = False
        for i, lens in enumerate(boxes[box]):
            if lens[0] == txt:
                Changed = True
                boxes[box][i][1] = focal
        if not Changed:
            boxes[box].append([txt, focal])
    else:
        boxes[box] = [[txt, focal]]
    
    return boxes

# Challenge 1
result = 0
values = []
for txt in strings:
    val = 0
    for ch in txt:
        val = (val+ord(ch))*17%256
    values.append(val)

result = sum(values)

print("CH1: " + str(result))
# 522547

# Challenge 2
boxes = {}
for txt in strings:
    box = 0
    for ch in txt:
        if ch == '-' or ch == '=':
            break
        box = (box+ord(ch))*17%256
    
    if txt[-1] == '-':
        boxes = dash(boxes, box, txt[0:-1])
    else:
        boxes = equals(boxes, box, txt[0:-2], int(txt[-1]))

result = 0
values = []
for box in boxes:
    for i, slot in enumerate(boxes[box]):
        values.append((box+1)*(i+1)*slot[1])

result = sum(values)

print("CH2: " + str(result))
# 229271