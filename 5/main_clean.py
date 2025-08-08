import sys
import re

f = open("input.txt").read().strip()
    
seeds, *convs = f.split('\n\n')
seeds = [int(i) for i in (seeds.split(":")[1].split())]
convs = [[[int(x) for x in line.split()] for line in lines.split('\n')[1:]] for lines in convs]     

# Challenge 1
Ch1 = []
for seed in seeds:
    for cv in convs:
        for dest, src, len in cv:
            if src <= seed < src + len:
                seed = dest + seed - src
                break         
    Ch1.append(seed)

print("CH1: " + str(min(Ch1)))       
# 31599214

# Challenge 2
Ch2 = []
seeds = list(zip(seeds[::2], seeds[1::2]))

for seed_st, seed_len in seeds:
    curr_seed = [(seed_st, seed_st+seed_len)]
    
    for cv in convs:
        conv_seeds = []
        
        for dest, src, len in cv:
            not_conv_seeds = []
            src_end = src + len
            
            while curr_seed:
                c_seed_start, c_seed_end = curr_seed.pop()
                
                # Before Interval
                if c_seed_start < src:
                    not_conv_seeds.append((c_seed_start, min(src, c_seed_end)))
                
                # Somewhere Between
                if min(src_end, c_seed_end) > max(src, c_seed_start):
                    conv_seeds.append((max(src, c_seed_start)-src+dest, min(src_end, c_seed_end)-src+dest))
                    
                # After Interval
                if c_seed_end > src_end:
                    not_conv_seeds.append((max(src_end, c_seed_start), c_seed_end))
                    
            curr_seed = not_conv_seeds
                    
        curr_seed = curr_seed + conv_seeds
    
    Ch2.append(min(curr_seed)[0])           

print("CH2: " + str(min(Ch2)))
# 20358599