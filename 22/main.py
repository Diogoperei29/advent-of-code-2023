import sys
import re
import math
from itertools import combinations
from collections import defaultdict, Counter
from operator import itemgetter
from functools import cache
import copy
import time

f = open("input.txt").read().strip()
bricks = [] # [ pos, ext, ncubes]
max_x, max_y, max_z = 0, 0, 0
for line in f.split('\n'):
    xa, ya, za = [int(a) for a in line.split('~')[0].split(',')]
    xb, yb, zb = [int(b) for b in line.split('~')[1].split(',')] # always bigger
    
    if xa != xb:
        bricks.append([(xa, ya, za), 'x', xb-xa+1])
    elif ya != yb:
        bricks.append([(xa, ya, za), 'y', yb-ya+1])
    elif za != zb:
        bricks.append([(xa, ya, za), 'z', zb-za+1])
    else:
        bricks.append([(xa, ya, za)])
        
max_x = max([(brick[0][0]+brick[2]-1 if len(brick) > 1 else brick[0][0]) for brick in bricks ])
max_y = max([(brick[0][1]+brick[2]-1 if len(brick) > 1 else brick[0][1]) for brick in bricks ])
max_z = max([(brick[0][2]+brick[2]-1 if len(brick) > 1 else brick[0][2]) for brick in bricks ])

board = []
for z in range(0, max_z+1):
    new_y = []
    for y in range(0, max_y+1):
        new_x = []
        for x in range(0, max_x+1):
            new_x.append(False)
        new_y.append(new_x)
    board.append(new_y)
            
bricks = sorted(bricks, key=lambda z: z[0][2])
#print(bricks)
#for brick in bricks:
#    print(brick)

def is_brick_falling(board, brick):
    global max_x, max_y
    
    if brick[0][2] == 1:
        return False
    
    if len(brick) <= 1 or brick[1] == 'z':
        if board[brick[0][2]-1][brick[0][1]][brick[0][0]] == False:
            return True
        return False
        
    elif brick[1] == 'x':
        for x in range(brick[0][0], brick[0][0]+brick[2]):
            if board[brick[0][2]-1][brick[0][1]][x] == True:
                return False
        return True

    elif brick[1] == 'y':
        for y in range(brick[0][1], brick[0][1]+brick[2]):
            if board[brick[0][2]-1][y][brick[0][0]] == True:
                return False
        return True
    print(brick)
    assert 1==0

def add_brick_to_board(board, brick):
    
    if len(brick) <= 1:
        assert board[brick[0][2]][brick[0][1]][brick[0][0]] == False
        board[brick[0][2]][brick[0][1]][brick[0][0]] = True
        
    elif brick[1] == 'x':
        for x in range(brick[0][0], brick[0][0]+brick[2]):
            assert board[brick[0][2]][brick[0][1]][x] == False
            board[brick[0][2]][brick[0][1]][x] = True
            
    elif brick[1] == 'y':
        for y in range(brick[0][1], brick[0][1]+brick[2]):
            assert board[brick[0][2]][y][brick[0][0]] == False
            board[brick[0][2]][y][brick[0][0]] = True
            
    elif brick[1] == 'z':
        for z in range(brick[0][2], brick[0][2]+brick[2]):
            assert board[z][brick[0][1]][brick[0][0]] == False
            board[z][brick[0][1]][brick[0][0]] = True

def remove_brick_from_board(board, brick):
    
    if len(brick) <= 1:
        board[brick[0][2]][brick[0][1]][brick[0][0]] = False
        
    elif brick[1] == 'x':
        for x in range(brick[0][0], brick[0][0]+brick[2]):
            board[brick[0][2]][brick[0][1]][x] = False
            
    elif brick[1] == 'y':
        for y in range(brick[0][1], brick[0][1]+brick[2]):
            board[brick[0][2]][y][brick[0][0]] = False
            
    elif brick[1] == 'z':
        for z in range(brick[0][2], brick[0][2]+brick[2]):
            board[z][brick[0][1]][brick[0][0]] = False       

def shift_down(board, brick):
    
    shifted = False
    while is_brick_falling(board, brick):
        shifted = True
        remove_brick_from_board(board, brick)
        brick[0] = (brick[0][0], brick[0][1], brick[0][2]-1)
        add_brick_to_board(board, brick)
        # shift down
    return shifted

# Add all bricks to board
for b, brick in enumerate(bricks):
    add_brick_to_board(board, brick)
    shift_down(board, bricks[b])
#for z in range(max_z-1, -1, -1):
#    print(board[z][2])

# Challenge 1
result = 0

#print(bricks)
for b, brick in enumerate(bricks):
    remove_brick_from_board(board, brick)
    result += 1
    for br in range(b+1, len(bricks)):
        if is_brick_falling(board, bricks[br]):
            result -= 1
            break
            
    add_brick_to_board(board, brick)

print("CH1: ",str(result))
# 409

# Challenge 2
result = 0
for b, brick in enumerate(bricks):
    tmp_board = copy.deepcopy(board)
    tmp_bricks = copy.deepcopy(bricks)
    remove_brick_from_board(tmp_board, tmp_bricks[b])
    for br in range(b+1, len(tmp_bricks)):
        if shift_down(tmp_board, tmp_bricks[br]):
            result += 1

print("CH2: ",str(result))
# 61097