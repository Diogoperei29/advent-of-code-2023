import sys
import re
import collections
import math

f = open("input.txt").read().strip()

seqs = [[int(x) for x in l.split()] for l in f.split('\n')]


# Challenge 1
result = 0

for seq in seqs:
    
    curr_seq = seq
    seq_table = [curr_seq]
    while any(curr_seq):
        tmp_v = []
        for i, v in enumerate(curr_seq):
            
            if i == 0:
                continue
            
            tmp_v.append(curr_seq[i] - curr_seq[i-1])
        curr_seq = tmp_v
        seq_table.append(tmp_v)
    
    n = len(seq_table)
    next_sq = 0
    for sq in reversed(seq_table):
        
        next_sq = sq[-1] + next_sq
    result += next_sq

print("CH1: " + str(result))
#

# Challenge 2
result = 0

for seq in seqs:
    
    curr_seq = seq
    seq_table = [curr_seq]
    while any(curr_seq):
        tmp_v = []
        for i, v in enumerate(curr_seq):
            
            if i == 0:
                continue
            
            tmp_v.append(curr_seq[i] - curr_seq[i-1])
        curr_seq = tmp_v
        seq_table.append(tmp_v)
    
    n = len(seq_table)
    next_sq = 0
    for sq in reversed(seq_table):
        
        next_sq = sq[0] - next_sq
    result += next_sq
    
print("CH2: " + str(result))
#