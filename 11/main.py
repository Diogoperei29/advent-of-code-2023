import sys
import re
import collections
import math

f = open("input.txt").read().strip()
           
matrix = [[x for x in line] for line in f.split('\n')]
galaxy = {}
big_rows = []
big_cols = []

for x, col in enumerate(matrix[0]):
    if not '#' in [z[x] for z in matrix]:
        big_cols.append(x)

for y, row in enumerate(matrix):
    if not '#' in row:
        big_rows.append(y)

count = 0
for y, ln in enumerate(matrix):
    for x, c in enumerate(ln):
        if '#' == c:
            galaxy[(x, y)] = {}
            count += 1
            
# Challenge 1/2
PART2 = True # CHANGE FOR PART 1

for (gx, gy) in galaxy:
    if (gx, gy) not in galaxy[(gx, gy)]:
        for (nx, ny) in galaxy:
            if (nx, ny) != (gx, gy):
                extra = 0
                
                for i in big_cols:
                    if i in range(min(nx,gx), max(nx,gx)):
                        extra += (999999 if PART2 else 1)
                        
                for j in big_rows:
                    if j in range(min(ny,gy), max(ny,gy)):
                        extra += (999999 if PART2 else 1)
                        
                galaxy[(gx, gy)][(nx, ny)] = abs(ny-gy)+abs(nx-gx) + extra
                
result = 0
galaxy_checked = []
for (gx, gy) in galaxy:
    for (nx, ny) in galaxy[(gx, gy)]:
        if (nx, ny) not in galaxy_checked:
            result += galaxy[(gx, gy)][(nx, ny)]
    galaxy_checked.append((gx, gy))

print("CH2:" if PART2 else "CH1:",str(result))