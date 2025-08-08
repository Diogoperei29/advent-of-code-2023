import sys
import re
import collections
import math

f = open("input.txt").read().strip()
seqs = [[int(x) for x in l.split()] for l in f.split('\n')]

def get_next_in_seq(sq):
    if not any(sq):
        return 0

    diffs = []
    for i in range(len(sq)-1):
        diffs.append(sq[i+1] - sq[i])
        
    return sq[-1] + get_next_in_seq(diffs)
    
# Challenge 1
result = 0
for seq in seqs:
    result += get_next_in_seq(seq)
print("CH1: " + str(result))

# Challenge 2
result = 0
for seq in seqs:
    result += get_next_in_seq(list(reversed(seq)))
print("CH2: " + str(result))
