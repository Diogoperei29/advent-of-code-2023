import sys
import re
import math
from collections import defaultdict

f = open("input.txt").read().strip()

times, dists = [[int(x) for x in lines.split(":")[1].split()] for lines in f.split('\n')]
races = list(zip(times, dists))
n_races = len(times)

def x_min_max(dist, time):
    x_min = math.ceil (( -time+math.sqrt(time**2.0-4.0*dist) ) / (-2.0) + 0.01)
    x_max = math.floor(( -time-math.sqrt(time**2.0-4.0*dist) ) / (-2.0) - 0.01)
    return x_min, x_max
   
# Challenge 1
result = 1
for time, dist in races:
    x_min, x_max = x_min_max(dist, time)
    result *= (x_max - x_min + 1)

print("CH1: " + str(result))
# 288

# Challenge 2
result = 0
times = ''.join(str(x) for x in times)
dists = ''.join(str(x) for x in dists)
x_min, x_max = x_min_max(int(dists),int(times))
result = (x_max - x_min + 1)

print("CH2: " + str(result))
#