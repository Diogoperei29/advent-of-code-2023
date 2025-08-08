import sys
import re
import collections
import math
from itertools import combinations
from functools import cache
import time

f = open("input.txt").read().strip()
data = f.split('\n\n')
mirrors = [[[a for a in line]for line in mirror.split('\n')] for mirror in data]

PART2 = True

def get_difs(a,b):
    diffs = 0
    for i in range(0,len(a)):
        if a[i] != b[i]:
            diffs += 1
    return diffs

# line_i = left of reflection attempting
def get_rows_reflection(mirror, row_i, max_rows):
    
    if row_i == max_rows:
        return 0
    
    rows_n = 0
    diffs = 0
    dif_counter = 0

    n_comp = min(row_i+1,max_rows-row_i-1)
    for k, i in enumerate(range(max(0, row_i-n_comp+1), row_i+1)):
        A_i = i
        A_row = mirror[A_i]
        B_i = row_i+n_comp-k
        B_row = mirror[B_i]
        
        diffs = get_difs(A_row, B_row)
        
        if diffs == 1 and PART2:
            dif_counter += 1
            if dif_counter > 1:
                break
            
        if not A_row == B_row and (diffs > 1 or not PART2):
            break
        
        rows_n += 1
    
    if rows_n == n_comp and rows_n != 0 and (dif_counter == 1 or not PART2):
        return row_i+1
    
    return get_rows_reflection(mirror, row_i+1, max_rows)
    

# Challenge 1
result = 0
for mirror in mirrors:
    max_cols = len(mirror[0])
    max_rows = len(mirror)
    upper_rows = 0
    left_cols = 0
    
    # line_i = left of reflection point
    upper_rows = get_rows_reflection(mirror, 0, max_rows)
    mirror_t = [list(x) for x in zip(*mirror)]
    left_cols = get_rows_reflection(mirror_t, 0, max_cols)

    result += left_cols+100*upper_rows
    
print("CH2: " if PART2 else "CH1: ",str(result))
#30535  30844
